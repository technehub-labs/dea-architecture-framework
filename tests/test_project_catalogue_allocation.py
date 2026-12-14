"""Tests for deterministic OpenDEAM-to-catalogue allocation projection."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from project_catalogue_allocation import ProjectionError, project_pointer, render_pointer


def model_with(*entities):
    return {"model": {"version": "0.9.3"}, "allocation": {"entities": list(entities)}}


def role():
    return {
        "entity_id": "dea:entity-role",
        "class_alias": "ROL",
        "display_name": "Role",
        "layer": "L3",
        "building_block": "L3-people-skills-culture",
        "status": "existing",
        "catalog_repo": "dea-catalog-roles",
    }


def base_pointer():
    return {
        "catalog": {
            "name": "Role",
            "repo": "technehub-labs/dea-catalog-roles",
            "status": "active",
        },
        "links": {"root_model": "https://github.com/technehub-labs/dea-architecture-framework"},
        "description": "Catalogue-owned description.",
    }


def test_projects_role_allocation_and_lifecycle_without_changing_catalogue_status():
    result = project_pointer(model_with(role()), base_pointer(), "dea-catalog-roles")
    assert result["metamodel"]["version"] == "v0.9.3"
    assert result["metamodel"]["entity_id"] == "dea:entity-role"
    assert result["metamodel"]["class_alias"] == "ROL"
    assert result["metamodel"]["layer"] == "L3"
    assert result["metamodel"]["building_block"] == "L3-people-skills-culture"
    assert result["metamodel"]["lifecycle_status"] == "existing"
    assert result["catalog"]["status"] == "active"
    assert result["description"] == "Catalogue-owned description."


def test_dimension_allocation_is_explicit_and_projected():
    concept = {
        "entity_id": "dea:entity-concept",
        "class_alias": "CON",
        "display_name": "Concept",
        "dimension": "semantic-dimension",
        "scope_layers": ["L1", "L2", "L3", "L4", "L5"],
        "status": "planned",
        "catalog_repo": "dea-catalog-concepts",
    }
    result = project_pointer(model_with(concept), base_pointer(), "dea-catalog-concepts")
    assert result["metamodel"]["dimension"] == "semantic-dimension"
    assert result["metamodel"]["scope_layers"] == ["L1", "L2", "L3", "L4", "L5"]
    assert "layer" not in result["metamodel"]


def test_dimension_without_allocator_fails_closed():
    concept = {
        "entity_id": "dea:entity-concept",
        "class_alias": "CON",
        "display_name": "Concept",
        "scope_layers": ["L1", "L2"],
        "status": "planned",
        "catalog_repo": "dea-catalog-concepts",
    }
    with pytest.raises(ProjectionError, match="must explicitly declare dimension"):
        project_pointer(model_with(concept), base_pointer(), "dea-catalog-concepts")


def test_multi_entity_catalogue_projects_primary_and_additional_entities():
    first = role()
    first["catalog_repo"] = "dea-catalog-shared"
    second = {
        "entity_id": "dea:entity-technology",
        "class_alias": "TEC",
        "display_name": "Technology",
        "layer": "L5",
        "building_block": "L5-technology",
        "status": "planned",
        "catalog_repo": "dea-catalog-shared",
        "discriminator": "technology_kind",
    }
    result = project_pointer(model_with(first, second), base_pointer(), "dea-catalog-shared")
    assert result["metamodel"]["entity_id"] == "dea:entity-role"
    assert result["entities"][0]["entity_id"] == "dea:entity-technology"
    assert result["entities"][0]["discriminator"] == "technology_kind"
    assert result["metamodel"]["version"] == "v0.9.3"


def test_abstract_kernel_is_not_given_a_concrete_allocation():
    kernel = {
        "entity_id": "dea:entity-process",
        "class_alias": "PRC",
        "display_name": "Process",
        "abstract": True,
        "realized_in_layers": ["L3", "L4"],
        "status": "proposed",
        "catalog_repo": "dea-catalog-kernels",
    }
    result = project_pointer(model_with(kernel), base_pointer(), "dea-catalog-kernels")
    assert result["metamodel"]["abstract"] is True
    assert result["metamodel"]["realized_in_layers"] == ["L3", "L4"]
    assert "layer" not in result["metamodel"]
    assert "dimension" not in result["metamodel"]


def test_preserves_entity_extensions_only_for_matching_entity():
    pointer = base_pointer()
    pointer["metamodel"] = {
        "version": "v0.3.0",
        "entity_id": "dea:entity-role",
        "legacy_ids": ["old-role-id"],
        "viewer_url": "https://example.test/role",
    }
    result = project_pointer(model_with(role()), pointer, "dea-catalog-roles")
    assert result["metamodel"]["version"] == "v0.9.3"
    assert result["metamodel"]["legacy_ids"] == ["old-role-id"]
    assert result["metamodel"]["viewer_url"] == "https://example.test/role"


def test_does_not_preserve_extensions_from_a_different_primary_entity():
    pointer = base_pointer()
    pointer["metamodel"] = {"entity_id": "dea:entity-old", "legacy_ids": ["obsolete"]}
    result = project_pointer(model_with(role()), pointer, "dea-catalog-roles")
    assert "legacy_ids" not in result["metamodel"]


def test_projection_is_deterministic_and_idempotent():
    model = model_with(role())
    once = project_pointer(model, base_pointer(), "dea-catalog-roles")
    twice = project_pointer(model, once, "dea-catalog-roles")
    assert once == twice
    assert render_pointer(once, "0.9.3") == render_pointer(twice, "0.9.3")


def test_missing_catalogue_allocation_fails():
    with pytest.raises(ProjectionError, match="no OpenDEAM allocation entries"):
        project_pointer(model_with(role()), base_pointer(), "dea-catalog-other")
