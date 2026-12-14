"""Integrity tests for explicit OpenDEAM orthogonal-dimension allocation."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_model import dimension_allocation_errors


def sample_model(entity):
    return {
        "architecture": {
            "orthogonal_allocators": [
                {"id": "measurement-dimension"},
                {"id": "semantic-dimension"},
            ]
        },
        "allocation": {"entities": [entity]},
    }


def test_known_dimension_allocator_is_accepted():
    entity = {
        "class_alias": "CON",
        "dimension": "semantic-dimension",
        "scope_layers": ["L1", "L2"],
    }
    assert dimension_allocation_errors(sample_model(entity)) == []


def test_missing_dimension_allocator_is_rejected():
    entity = {"class_alias": "CON", "scope_layers": ["L1", "L2"]}
    assert dimension_allocation_errors(sample_model(entity)) == [
        "integrity: CON is a dimension entity and must declare dimension"
    ]


def test_unknown_dimension_allocator_is_rejected():
    entity = {
        "class_alias": "CON",
        "dimension": "unregistered-dimension",
        "scope_layers": ["L1", "L2"],
    }
    assert dimension_allocation_errors(sample_model(entity)) == [
        "integrity: CON references unknown orthogonal allocator unregistered-dimension"
    ]


def test_layer_allocated_entity_cannot_declare_dimension():
    entity = {
        "class_alias": "ROL",
        "layer": "L3",
        "dimension": "measurement-dimension",
    }
    assert dimension_allocation_errors(sample_model(entity)) == [
        "integrity: ROL is layer-allocated but declares dimension measurement-dimension"
    ]


def test_current_root_model_assigns_each_dimension_to_the_correct_allocator():
    from pathlib import Path
    import yaml

    root = Path(__file__).resolve().parents[1]
    model = yaml.safe_load((root / "model" / "opendeam-model.yaml").read_text())
    assert dimension_allocation_errors(model) == []
    dimensions = {
        entity["class_alias"]: entity["dimension"]
        for entity in model["allocation"]["entities"]
        if "layer" not in entity
    }
    assert dimensions["CON"] == "semantic-dimension"
    assert dimensions["MTR"] == "measurement-dimension"
    assert set(dimensions.values()) == {"semantic-dimension", "measurement-dimension"}
