# CR-AR-FMWK-22: Allocate the EcosystemActor catalogue

**Status:** Proposed (this PR)  
**Owner:** Emmanuel A. Otchere  
**Date:** 2026-12-29  
**Model version:** 0.9.4 → 0.9.5  
**Depends on:** CR-MET-029 AC-13; dea-governance#76; dea-metamodel EcosystemActor entity contract

## 1. Decision

Allocate the OpenDEAM EcosystemActor entity to the dedicated catalogue repository `technehub-labs/dea-catalog-ecosystem-actors`.

| Entity | Alias | Layer | Building block | Catalogue |
|---|---|---|---|---|
| `dea:entity-ecosystem-actor` | `EA` | L1 | `L1-external-parties` | `dea-catalog-ecosystem-actors` |

The entity retains `status: planned`. This allocation does not promote the entity to existing, admit any EcosystemActor records, assert Party identity, or authorize migration/cutover.

## 2. Semantic boundary

EcosystemActor denotes an external party that actively exchanges value with the enterprise. It is distinct from:
- **Actor** — an entity with agency/participation in an enterprise action; Actor and EcosystemActor are not interchangeable catalogue records.
- **Stakeholder** — a party affected by or engaged with the enterprise, including parties without active value exchange.
- **EcosystemPlatform** — a standing multi-sided structure hosted by the enterprise; it is not a participant record.
- **Party / DigitalIdentity** — identity and representation concerns remain governed by CR-MET-029 and CR-MET-031; no identity is inferred from names, archetypes, external references or relationships.

The EcosystemActor catalogue must not duplicate records from Actors, Stakeholders or Ecosystem Platforms. Cross-catalogue references require canonical target identifiers and explicit typed relationships; no inferred mapping or stage-level performer reference is introduced.

## 3. Allocation invariants

1. The root model remains the sole authority for entity allocation.
2. The entity retains class alias `EA`, layer `L1`, building block `L1-external-parties` and `planned` lifecycle status.
3. The only allocation change in this CR is `catalog_repo: null` to `catalog_repo: dea-catalog-ecosystem-actors`.
4. The consumer pointer is generated from the approved immutable OpenDEAM release by the canonical allocation projection receiver; it is not independently authored.
5. The metamodel's `catalog_repo`/allocation projections must be reconciled only through the established metamodel release and consumer projection process.
6. The catalogue starts empty. Population requires a separate evidence-based admission/change tranche and applicable owner review.

## 4. Consequences

The root-model release fan-out will discover the new catalogue from the non-null allocation. The consumer must install and qualify the allocation-projection receiver before a published model release is dispatched. Governance receiver registration and cross-catalogue conformance are separate implementation gates; allocation alone does not satisfy them.

## 5. Acceptance

- Root-model schema and semantic validation pass.
- Allocation validation confirms the exact entity ID, alias, layer, building block and repository target.
- Existing allocation uniqueness and relationship validation remain green.
- The new repository installs the canonical allocation receiver and projects the pointer from the published immutable model ref.
- The empty catalogue passes allocation, schema, index, authorship and conformance checks.
- No entity records, Party links, Actor/Stakeholder conversions or Value Stream performer references are added by this CR.
