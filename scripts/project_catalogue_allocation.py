#!/usr/bin/env python3
"""Project one catalogue's allocation declaration from the canonical OpenDEAM model.

The root model owns entity allocation and lifecycle. Catalogue repositories own
their catalogue identity, status, descriptive content, links, and CATALOG.yaml.
This tool updates only the allocation-bearing metamodel block and optional
multi-entity entities list; it never writes to a consumer repository.

A dimension-allocated entity must explicitly declare dimension in the root
model. scope_layers alone is not sufficient to infer which orthogonal
allocator owns it. Until that source-model field is present, projection fails
closed rather than guessing.
"""

from __future__ import annotations

import argparse
import copy
import sys
from pathlib import Path
from typing import Any

import yaml

VIEWER_BASE = "https://technehub-labs.github.io/metamodel/?entity="
ALLOCATION_FIELDS = {
    "version", "entity_id", "class_alias", "display_name", "layer",
    "building_block", "dimension", "scope_layers", "discriminator",
    "lifecycle_status", "abstract", "realized_in_layers",
}


class ProjectionError(ValueError):
    """Raised when the root model cannot produce an unambiguous projection."""


def _catalog_slug(value: str) -> str:
    return value.rstrip("/").split("/")[-1].removesuffix(".git")


def _load_yaml(path: Path) -> dict[str, Any]:
    try:
        value = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise ProjectionError(f"cannot read YAML {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise ProjectionError(f"{path} must contain a YAML mapping")
    return value


def _project_entity(entity: dict[str, Any], prior: dict[str, Any] | None = None) -> dict[str, Any]:
    entity_id = entity.get("entity_id")
    alias = entity.get("class_alias")
    if not isinstance(entity_id, str) or not entity_id:
        raise ProjectionError("allocation entry is missing entity_id")
    if not isinstance(alias, str) or not alias:
        raise ProjectionError(f"{entity_id}: allocation entry is missing class_alias")

    projected: dict[str, Any] = {}
    if prior:
        projected = {
            key: copy.deepcopy(value)
            for key, value in prior.items()
            if key not in ALLOCATION_FIELDS
        }

    projected["entity_id"] = entity_id
    projected["class_alias"] = alias
    projected["display_name"] = entity.get("display_name", alias)

    if entity.get("abstract") is True:
        # Abstract kernels are realized by specializations. Their consumer
        # pointer must not claim a concrete layer or orthogonal dimension.
        projected["abstract"] = True
        if entity.get("realized_in_layers"):
            projected["realized_in_layers"] = list(entity["realized_in_layers"])
    elif "layer" in entity:
        if not entity.get("building_block"):
            raise ProjectionError(f"{entity_id}: layer allocation has no building_block")
        projected["layer"] = entity["layer"]
        projected["building_block"] = entity["building_block"]
    else:
        dimension = entity.get("dimension")
        if not isinstance(dimension, str) or not dimension:
            raise ProjectionError(
                f"{entity_id}: dimension allocation must explicitly declare dimension "
                "in the OpenDEAM root model; scope_layers is not enough"
            )
        scope_layers = entity.get("scope_layers")
        if not isinstance(scope_layers, list) or not scope_layers:
            raise ProjectionError(f"{entity_id}: dimension allocation must declare scope_layers")
        projected["dimension"] = dimension
        projected["scope_layers"] = list(scope_layers)

    if entity.get("discriminator"):
        projected["discriminator"] = entity["discriminator"]
    if entity.get("status"):
        # Do not map root lifecycle onto catalogue-owned catalog.status.
        projected["lifecycle_status"] = entity["status"]

    projected.setdefault("viewer_url", f"{VIEWER_BASE}{alias}")
    return projected


def project_pointer(model: dict[str, Any], pointer: dict[str, Any], catalog_repo: str) -> dict[str, Any]:
    """Return a projected pointer while preserving catalogue-owned metadata."""
    try:
        model_version = str(model["model"]["version"])
        allocations = model["allocation"]["entities"]
    except (KeyError, TypeError) as exc:
        raise ProjectionError(f"model is missing model.version or allocation.entities: {exc}") from exc

    repo_slug = _catalog_slug(catalog_repo)
    selected = [
        entity for entity in allocations
        if _catalog_slug(str(entity.get("catalog_repo", ""))) == repo_slug
    ]
    if not selected:
        raise ProjectionError(f"no OpenDEAM allocation entries reference catalogue {repo_slug}")

    result = copy.deepcopy(pointer)
    prior_primary = result.get("metamodel") if isinstance(result.get("metamodel"), dict) else {}
    prior_extras = result.get("entities") if isinstance(result.get("entities"), list) else []
    prior_by_id: dict[str, dict[str, Any]] = {}
    if prior_primary.get("entity_id"):
        prior_by_id[prior_primary["entity_id"]] = prior_primary
    for entry in prior_extras:
        if isinstance(entry, dict) and entry.get("entity_id"):
            prior_by_id[entry["entity_id"]] = entry

    projected = [
        _project_entity(entity, prior_by_id.get(entity.get("entity_id")))
        for entity in selected
    ]

    result["metamodel"] = {"version": f"v{model_version}", **projected[0]}
    if len(projected) > 1:
        result["entities"] = projected[1:]
    else:
        result.pop("entities", None)
    return result


def render_pointer(pointer: dict[str, Any], source_version: str) -> str:
    header = (
        f"# Allocation projection from OpenDEAM v{source_version}. "
        "Generated by scripts/project_catalogue_allocation.py; do not edit allocation fields.\n"
    )
    return header + yaml.safe_dump(
        pointer, sort_keys=False, default_flow_style=False, allow_unicode=True
    )


def run(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=Path("model/opendeam-model.yaml"))
    parser.add_argument("--version-file", type=Path, default=None)
    parser.add_argument("--pointer", type=Path, required=True)
    parser.add_argument("--catalog-repo", required=True, help="Catalogue repo slug or owner/repo")
    parser.add_argument("--check", action="store_true", help="Fail if the pointer is not current")
    parser.add_argument("--stdout", action="store_true", help="Write projected YAML to stdout")
    args = parser.parse_args(argv)

    try:
        model = _load_yaml(args.model)
        pointer = _load_yaml(args.pointer)
        version = str(model["model"]["version"])
        version_file = args.version_file or (args.model.parent.parent / "VERSION")
        if version_file.is_file():
            pinned_version = version_file.read_text(encoding="utf-8").strip()
            if pinned_version != version:
                raise ProjectionError(
                    f"model.version {version} does not match VERSION file {pinned_version}"
                )
        projected = project_pointer(model, pointer, args.catalog_repo)
        rendered = render_pointer(projected, version)
        current = args.pointer.read_text(encoding="utf-8")
    except (OSError, KeyError, TypeError, ProjectionError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if current != rendered:
            print(
                f"STALE: {args.pointer} does not match the OpenDEAM v{version} "
                f"projection for {args.catalog_repo}",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {args.pointer} matches OpenDEAM v{version} for {args.catalog_repo}")
        return 0

    if args.stdout:
        sys.stdout.write(rendered)
        return 0

    args.pointer.write_text(rendered, encoding="utf-8")
    print(f"UPDATED: {args.pointer} from OpenDEAM v{version} for {args.catalog_repo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
