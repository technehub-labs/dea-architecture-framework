from __future__ import annotations

import json
from io import BytesIO

import pytest

from dispatch_catalogue_consumers import build_payload, collect_consumers, dispatch_consumers


def sample_model():
    return {
        "model": {"version": "0.9.3"},
        "allocation": {"entities": [
            {"entity_id": "dea:entity-role", "catalog_repo": "dea-catalog-roles"},
            {"entity_id": "dea:entity-skill", "catalog_repo": "technehub-labs/dea-catalog-skills"},
            {"entity_id": "dea:entity-role-extra", "catalog_repo": "dea-catalog-roles"},
            {"entity_id": "dea:entity-unallocated", "catalog_repo": None},
        ]},
    }


def test_collect_consumers_groups_entities_and_sorts_deterministically():
    assert collect_consumers(sample_model()) == [
        {"repository": "technehub-labs/dea-catalog-roles",
         "entity_ids": ["dea:entity-role", "dea:entity-role-extra"]},
        {"repository": "technehub-labs/dea-catalog-skills",
         "entity_ids": ["dea:entity-skill"]},
    ]


def test_invalid_catalog_repo_fails_closed():
    model = sample_model()
    model["allocation"]["entities"][0]["catalog_repo"] = "owner/a/b"
    with pytest.raises(ValueError, match="invalid catalog_repo"):
        collect_consumers(model)


def test_payload_has_stable_event_identity_and_separate_model_ref_and_commit():
    args = dict(
        model_ref="v0.9.3",
        model_commit_sha="abc123",
        source_run_id="991",
        target_repository="technehub-labs/dea-catalog-roles",
        entity_ids=["dea:entity-role"],
    )
    first = build_payload(sample_model(), **args)
    second = build_payload(sample_model(), **args)
    assert first == second
    assert first["root_model_version"] == "0.9.3"
    assert first["root_model_ref"] == "v0.9.3"
    assert first["root_model_commit_sha"] == "abc123"
    assert first["target_repository"] == "technehub-labs/dea-catalog-roles"
    assert len(first["event_id"]) == 64


class FakeResponse:
    def __init__(self, status, body=b""):
        self.status = status
        self.body = body

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def read(self):
        return self.body


def test_dispatch_sends_one_event_per_prepared_consumer_and_reports_unprepared():
    calls = []

    def opener(request, timeout=20):
        calls.append((request.full_url, request.method, request.data))
        if request.full_url.endswith("/repos/technehub-labs/dea-catalog-roles"):
            return FakeResponse(200)
        if request.full_url.endswith("/repos/technehub-labs/dea-catalog-roles/contents/.github/workflows/opendeam-projection.yml?ref=main"):
            return FakeResponse(200)
        if request.full_url.endswith("/repos/technehub-labs/dea-catalog-roles/dispatches"):
            return FakeResponse(204)
        if request.full_url.endswith("/repos/technehub-labs/dea-catalog-skills"):
            return FakeResponse(200)
        if request.full_url.endswith("/repos/technehub-labs/dea-catalog-skills/contents/.github/workflows/opendeam-projection.yml?ref=main"):
            from urllib.error import HTTPError
            raise HTTPError(request.full_url, 404, "not found", {}, BytesIO(b""))
        raise AssertionError(request.full_url)

    results = dispatch_consumers(
        sample_model(), model_ref="v0.9.3", model_commit_sha="abc123",
        source_run_id="991", token="test-token", opener=opener,
    )
    assert [r["state"] for r in results] == ["dispatched", "unprepared"]


def test_dispatch_marks_consumer_without_receiver_unprepared():
    model = {"model": {"version": "0.9.3"}, "allocation": {"entities": [
        {"entity_id": "dea:entity-role", "catalog_repo": "dea-catalog-roles"}
    ]}}
    def opener(request, timeout=20):
        if request.method == "GET" and "/contents/" not in request.full_url:
            return FakeResponse(200)
        if request.method == "GET":
            from urllib.error import HTTPError
            raise HTTPError(request.full_url, 404, "not found", {}, BytesIO(b""))
        raise AssertionError("unprepared consumers must not be dispatched")

    results = dispatch_consumers(
        model, model_ref="v0.9.3", model_commit_sha="abc123",
        source_run_id="991", token="test-token", opener=opener,
    )
    assert results[0]["state"] == "unprepared"


def test_missing_repository_is_reported_without_dispatch():
    model = {"model": {"version": "0.9.3"}, "allocation": {"entities": [
        {"entity_id": "dea:entity-role", "catalog_repo": "dea-catalog-roles"}
    ]}}
    def opener(request, timeout=20):
        from urllib.error import HTTPError
        raise HTTPError(request.full_url, 404, "not found", {}, BytesIO(b""))
    results = dispatch_consumers(
        model, model_ref="v0.9.3", model_commit_sha="abc123",
        source_run_id="991", token="test-token", opener=opener,
    )
    assert results[0]["state"] == "missing"
