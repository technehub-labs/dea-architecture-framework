#!/usr/bin/env python3
"""Dispatch versioned OpenDEAM allocation events to prepared catalogue consumers.

The root model is the sole registration source: distinct non-null catalog_repo
values under allocation.entities define the consumer set. A consumer is
prepared only when its default branch contains the agreed receiver workflow.
This dispatcher never writes to consumer repositories.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

RECEIVER_WORKFLOW = ".github/workflows/opendeam-projection.yml"
EVENT_TYPE = "opendeam-allocation-projection"


def collect_consumers(model: dict[str, Any]) -> list[dict[str, Any]]:
    try:
        entities = model["allocation"]["entities"]
    except (KeyError, TypeError) as exc:
        raise ValueError("model must contain allocation.entities") from exc
    if not isinstance(entities, list):
        raise ValueError("allocation.entities must be a list")

    grouped: dict[str, set[str]] = {}
    for entity in entities:
        if not isinstance(entity, dict):
            raise ValueError("each allocation entity must be a mapping")
        repo = entity.get("catalog_repo")
        if repo is None:
            continue
        if not isinstance(repo, str) or not repo.strip():
            raise ValueError("catalog_repo must be null or a non-empty repository name")
        repo = repo.strip()
        full_name = repo if "/" in repo else f"technehub-labs/{repo}"
        parts = full_name.split("/")
        if len(parts) != 2 or not all(parts):
            raise ValueError(f"invalid catalog_repo value: {repo!r}")
        entity_id = entity.get("entity_id")
        if not isinstance(entity_id, str) or not entity_id:
            raise ValueError(f"{full_name}: allocation entry is missing entity_id")
        grouped.setdefault(full_name, set()).add(entity_id)

    return [
        {"repository": repo, "entity_ids": sorted(entity_ids)}
        for repo, entity_ids in sorted(grouped.items())
    ]


def build_payload(
    model: dict[str, Any],
    *,
    model_ref: str,
    model_commit_sha: str,
    source_run_id: str,
    target_repository: str,
    entity_ids: list[str],
) -> dict[str, Any]:
    version = str(model.get("model", {}).get("version", "")).strip()
    if not version:
        raise ValueError("model.model.version is required")
    if not all((model_ref, model_commit_sha, source_run_id, target_repository)):
        raise ValueError("model_ref, model_commit_sha, source_run_id and target_repository are required")
    identity = {
        "root_model_version": version,
        "root_model_ref": model_ref,
        "root_model_commit_sha": model_commit_sha,
        "source_run_id": str(source_run_id),
        "target_repository": target_repository,
        "entity_ids": sorted(entity_ids),
    }
    event_id = hashlib.sha256(
        json.dumps(identity, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()
    return {"event_id": event_id, **identity}


def _request(
    url: str,
    *,
    method: str,
    token: str,
    body: dict[str, Any] | None = None,
    opener: Callable[..., Any] = urlopen,
) -> tuple[int, bytes]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = Request(
        url,
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "OpenDEAM-catalogue-fanout",
            **({"Content-Type": "application/json"} if data is not None else {}),
        },
    )
    try:
        with opener(req, timeout=20) as response:
            return response.status, response.read()
    except HTTPError as exc:
        return exc.code, exc.read()
    except URLError as exc:
        raise RuntimeError(f"GitHub API request failed: {exc}") from exc


def dispatch_consumers(
    model: dict[str, Any],
    *,
    model_ref: str,
    model_commit_sha: str,
    source_run_id: str,
    token: str,
    api_url: str = "https://api.github.com",
    opener: Callable[..., Any] = urlopen,
) -> list[dict[str, Any]]:
    if not token:
        raise ValueError("GitHub dispatch token is required")
    results: list[dict[str, Any]] = []
    for consumer in collect_consumers(model):
        repo = consumer["repository"]
        base = f"{api_url.rstrip('/')}/repos/{repo}"
        status: dict[str, Any] = {
            "repository": repo,
            "entity_ids": consumer["entity_ids"],
        }

        repo_status, _ = _request(base, method="GET", token=token, opener=opener)
        if repo_status == 404:
            status.update(state="missing", detail="repository not found")
            results.append(status)
            continue
        if repo_status != 200:
            status.update(state="failed", detail=f"repository lookup returned HTTP {repo_status}")
            results.append(status)
            continue

        workflow_url = f"{base}/contents/{RECEIVER_WORKFLOW}?ref=main"
        workflow_status, _ = _request(workflow_url, method="GET", token=token, opener=opener)
        if workflow_status == 404:
            status.update(state="unprepared", detail=f"{RECEIVER_WORKFLOW} is not present on main")
            results.append(status)
            continue
        if workflow_status != 200:
            status.update(state="failed", detail=f"receiver lookup returned HTTP {workflow_status}")
            results.append(status)
            continue

        payload = build_payload(
            model,
            model_ref=model_ref,
            model_commit_sha=model_commit_sha,
            source_run_id=source_run_id,
            target_repository=repo,
            entity_ids=consumer["entity_ids"],
        )
        dispatch_status, _ = _request(
            f"{base}/dispatches",
            method="POST",
            token=token,
            body={"event_type": EVENT_TYPE, "client_payload": payload},
            opener=opener,
        )
        if dispatch_status == 204:
            status.update(state="dispatched", event_id=payload["event_id"])
        else:
            status.update(state="failed", detail=f"repository_dispatch returned HTTP {dispatch_status}")
        results.append(status)
    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=Path("model/opendeam-model.yaml"))
    parser.add_argument("--version-file", type=Path, default=Path("VERSION"))
    parser.add_argument("--model-ref", required=True, help="Published immutable OpenDEAM tag")
    parser.add_argument("--model-commit-sha", required=True)
    parser.add_argument("--source-run-id", required=True)
    parser.add_argument("--report", type=Path, default=Path("catalogue-dispatch-report.json"))
    parser.add_argument("--api-url", default="https://api.github.com")
    args = parser.parse_args(argv)

    try:
        import yaml
        model = yaml.safe_load(args.model.read_text(encoding="utf-8"))
        version = str(model["model"]["version"])
        pinned = args.version_file.read_text(encoding="utf-8").strip()
        if pinned != version:
            raise ValueError(f"model.version {version} does not match VERSION file {pinned}")
        results = dispatch_consumers(
            model,
            model_ref=args.model_ref,
            model_commit_sha=args.model_commit_sha,
            source_run_id=args.source_run_id,
            token=os.environ.get("MODEL_SYNC_TOKEN", ""),
            api_url=args.api_url,
        )
        report = {
            "root_model_version": version,
            "root_model_ref": args.model_ref,
            "root_model_commit_sha": args.model_commit_sha,
            "source_run_id": args.source_run_id,
            "results": results,
        }
        args.report.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        for result in results:
            print(f"{result['state'].upper():12} {result['repository']}: {result.get('detail', result.get('event_id', ''))}")
        failed = sum(result["state"] in {"failed", "missing"} for result in results)
        unprepared = sum(result["state"] == "unprepared" for result in results)
        print(f"\n{len(results)} consumers: {len(results)-failed-unprepared} dispatched, {unprepared} unprepared, {failed} failed/missing")
        return 1 if failed else 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
