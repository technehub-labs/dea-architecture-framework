# CR-AR-FMWK-18: Explicit Orthogonal Dimension Allocation

| Field | Value |
|---|---|
| **CR** | CR-AR-FMWK-18 |
| **Title** | Explicit Orthogonal Dimension Allocation |
| **Status** | Proposed (this PR) |
| **Scope** | OpenDEAM root model, schema, and validation |
| **Depends on** | ADR-0002 D1 (Measurement Dimension); ADR-0004 D2 (Semantic Dimension); CR-AR-FMWK-05 (Metric entity allocation); CR-AR-FMWK-11 (Metric dimension lifecycle) |
| **Version bump** | PATCH (0.9.2 → 0.9.3) |
| **Date** | 2026-12-14 |

## 1. Context

OpenDEAM already defines orthogonal allocators for measurement and semantics. Dimension entities have so far been recognized by the absence of `layer` and presence of `scope_layers`, leaving consumers to infer which allocator owns each entity. That inference is not sufficiently deterministic for generated catalogue pointers or independent conformance validation.

The catalogue allocation projector introduced in PR #37 therefore fails closed when a dimension entity does not explicitly name its allocator.

## 2. Decision

Add `dimension` to the allocation-entry schema. Its value is the identifier of an existing entry in `architecture.orthogonal_allocators`.

The root model now explicitly assigns:

| Entity family | Aliases | Allocator |
|---|---|---|
| Concept | CON | `semantic-dimension` |
| Performance Metric | MTR | `measurement-dimension` |
| Measurement programme entities | MMT, MOBS, IDS, BSL, PTG, THR, PIT, RPT, PRV, ANR, COR, CSH | `measurement-dimension` |

No allocator is created, renamed, or redefined. The assignments make explicit the existing semantics: Concept is the cross-cutting semantic concept graph (ADR-0004 D2); MTR and its measurement programme entities belong to the evaluative overlay (ADR-0002 D1; CR-AR-FMWK-05).

## 3. Validation contract

- Every allocation entry without `layer` must declare a non-empty `dimension`.
- The declared value must resolve to an `architecture.orthogonal_allocators[].id`.
- A layer-allocated entry must not declare `dimension`.
- Dimension entities continue to require valid `scope_layers` and must not declare `building_block`.
- The JSON Schema requires `dimension` when `scope_layers` is present; the semantic validator independently checks allocator resolution and layer/dimension exclusivity.
- Tests cover valid allocator resolution, missing allocator, unknown allocator, invalid dimension-on-layer allocation, and the complete current root-model mapping.

## 4. Version rationale

This is a patch-level contract completion. It does not add or remove entities, change entity identity, move an entity between layers or allocators, or alter the definitions of the existing orthogonal allocators. It makes the already-governed allocation explicit and machine-checkable, enabling deterministic projection.

No new ADR is required: the structural decisions establishing the two allocators are already accepted in ADR-0002 D1 and ADR-0004 D2. This CR records their explicit application to the root allocation entries.

## 5. Acceptance criteria

- [ ] All 14 dimension-allocated entities declare the correct allocator.
- [ ] Schema validation requires `dimension` for dimension entities.
- [ ] Model validation rejects missing and unknown allocator IDs.
- [ ] Model validation rejects `dimension` on a layer-allocated entity.
- [ ] Existing layer, abstract-kernel, relationship, lifecycle, and authorship validation remains green.
- [ ] Projector tests pass with OpenDEAM v0.9.3.
- [ ] `VERSION` and `model.version` both read `0.9.3`.
- [ ] Changelog and CR index record this change.

## 6. Boundaries

This CR does not update catalogue pointers, catalogue indexes, the OpenDEA metamodel release, or the fan-out workflow. Those remain downstream stages in issue #38. The Actor–Role fulfilment decision remains separate in `dea-metamodel#222`.
