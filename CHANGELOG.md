# Changelog

All notable changes to the OpenDEAM (dea-architecture-framework) repo are
documented here. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
this repository is governed by change requests (`change-requests/`) and
ADRs (`docs/ADRs/`).

## [Unreleased]

### CR-AR-FMWK-20: Catalogue Consumer Registration and Release Fan-Out

Derives the catalogue consumer set from distinct non-null `catalog_repo`
allocations in the root model and dispatches one versioned allocation event
per prepared consumer on release publication. The event separates semantic
model version, published model ref, resolved commit SHA, source run ID and
target repository; it carries the sorted entity IDs assigned to that consumer.
Prepared receivers are detected before dispatch, and each consumer is recorded
as dispatched, unprepared, missing or failed in a per-run JSON artifact.
Manual workflow dispatch supports retry against an already published tag.
The existing metamodel push notification remains separate. No root-model
semantics or model version change.

### CR-AR-FMWK-19: Independent Consumer Release-Pin Validation

Strengthens the reusable consumer workflow so pointer version, checked-out model version, and workflow model_ref must agree, and the pinned release must equal the current approved OpenDEAM VERSION on main. A deliberately older pin is accepted only through an explicit, reviewed, expiring `.opendeam-pin-exception.yaml` carrying the pinned version, reason, approver, expiry date, and change reference. Adds unit tests for stale matching pins, mismatched pointer/ref, invalid and expired exceptions, and current-release success. No model semantics or model version change.

### CR-AR-FMWK-18: Explicit Orthogonal Dimension Allocation

Makes the owning orthogonal allocator explicit on every dimension-allocated entity: `CON` uses `semantic-dimension`; `MTR` and the twelve measurement-programme entities use `measurement-dimension`. Extends the allocation schema and model validator to require the field for dimension entities, reject it on layer-allocated entities, and resolve every value against `architecture.orthogonal_allocators`. Adds negative controls for missing and unknown allocator IDs. This clarifies existing allocator semantics established by ADR-0002 D1 and ADR-0004 D2; no new allocator or entity reallocation is introduced. PATCH 0.9.2 → 0.9.3.

### CR-AR-FMWK-17: Role Status Promotion (ROL)

Promotes `dea:entity-role` from `planned` to `existing`. The Role catalogue now publishes 1,252 canonical records (`dea-catalog-roles` PR #46 merged), so the root-model lifecycle no longer reflects a merely planned catalogue. This is a one-line forward lifecycle transition under ADR-0002 D5; no ADR is required. PATCH `VERSION`/`model.version` 0.9.1 → 0.9.2. The consumer pointer is regenerated through the existing fan-out chain, never hand-edited.

### CR-AR-FMWK-16: Stakeholder Status Promotion (SH)

One-line promotion `scaffold` -> `existing` for dea:entity-stakeholder: the Stakeholders catalog landed its first canonical tranche on 2026-11-08 (11 records — 3 organisation/governance/community capacities + 8 regulators one-to-one with the regulations catalog's eight active records; `dea-catalog-stakeholders` CR-CATALOG-STRUCT-14, PR #17, all five workflows green), resolving the `check_catalog_index_matches_model` stale-scaffold warning (`scaffold` with `canonical > 0` signals stale model status). ADR-0002 D5 forward transition — PR-only, no ADR. VERSION/model.version PATCH 0.9.0 -> 0.9.1 (CR-AR-FMWK-14 one-line-promotion precedent). Companion metamodel promotion CR-MET-021.

### CR-AR-FMWK-15: Information Model Entity Allocation (IM)

Allocates dea:entity-information-model (alias IM, L4-information-knowledge, specializes INF, status planned, catalog_repo dea-catalog-information-models) - the conceptual/logical blueprint entity of the information family, distinct from InformationClass (band) and InformationAsset (consumable form). VERSION/model.version MINOR 0.8.2 -> 0.9.0. Note: ADR-0008 (Proposed) rebases to v0.10.0 when it lands. Enables dea-metamodel CR-MET-019 and the catalog-side CR-IM-CAT series.

### CR-AR-FMWK-14: Concept (CON) Status Promotion + CR-AR-FMWK-08 Record Correction

Corrects a factual error in CR-AR-FMWK-08 §4: `dea-catalog-concepts` was
recorded nonexistent due to a transient GitHub API 404 during that audit; it
has existed since 2026-07-21 (the renamed `dea-catalog-glossary`, ADR-0004
D2, absorbing `dea-catalog-taxonomy`), with continuous history through
CR-CON-01/02 and a full governance foundation. No `CATALOG.yaml`, zero
canonical entries — exactly the CR-06/07 `planned` evidence class. One-line
promotion `proposed → planned` for `dea:entity-concept`; roadmap
disposition-corrected note added. FR, PHR, INR, IA, KA re-verified genuinely
absent — create-on-content holds for them. Patch bump v0.8.1 → v0.8.2.
Carrier: `change-requests/CR-AR-FMWK-14-con-promotion.md`.

### CR-AR-FMWK-13: Supersedes/Replaces Vocabulary Resolution + Schema Hygiene

Resolves the CR-AR-FMWK-09 §4 deferral: entity identity supersession stays the
entity-level `supersedes` field (ISF precedent, EGV-004 continuity);
instance-level supersession stays with the metric programme; replacement/
retirement stays the Core `dea:replaces` + the existing deprecated/retired
lifecycle states. No `supersedes` rel_type value added. Closes a hygiene
gap: `supersedes` (ISF) and `legacy_ids` (PRC) were used in the model but
undeclared in the schema — both now declared. Adds `terminology.supersedes`
and validator rule 10 (targets must exist as entity_ids, no chains) with 3
negative controls verified. Patch bump v0.8.0 → v0.8.1. No entity or
relationship content changes. Carrier:
`change-requests/CR-AR-FMWK-13-supersedes-vocabulary.md`.

## [v0.8.0] - 2026-10-27

ADR-0007 (core anchor promotion), executed by CR-AR-FMWK-12. The
CR-004 Core/Profile split is now reflected upstream: 5 abstract
kernels (ArchitectureElement AE, Behavior BEH, Service SRV, Information
INF, Organization ORG) + 5 concrete entities (Decision DEC, Outcome OUT
in L2-intent; Requirement REQ, Constraint CST in L2-rules-guidance;
Change CHG in L3-people-skills-culture), all status planned, catalog_repo
null. 8 existing entities re-parented via one `specializes` field each
(PRC→BEH, BS→SRV, BO/DE/IA/KA/DP→INF, OU→ORG) + 5 specialization
edges. 10 identity mappings added to the identifier map. Model: 70 →
80 entities, 113 → 118 relationships. No existing entity_id,
class_alias, layer, building_block, or status changed; no validator or
schema change.

## [v0.7.7] - 2026-10-27

Consolidation release of the lifecycle truth-up and Metric programme
completion (CR-AR-FMWK-06 through CR-AR-FMWK-11; tags v0.7.2–v0.7.7).
70 entities (14 dimension), 27 building blocks, 113 relationships.

### CR-AR-FMWK-11: Metric Dimension-Entity Lifecycle Promotion (proposed → planned)

Closes the CR-AR-FMWK-08 §8 deferral with a documented governance
convention: dimension entities follow the same ordered lifecycle, but
their status expresses programme commitment, not catalog-content backing
— `planned` when admitted, allocated, and wired; `scaffold`/`existing`
never apply to a `catalog_repo: null` dimension entity unless a
per-entity catalog is later chartered. Validator rule 5 already enforces
this structurally, so the convention is self-enforcing; no validator or
schema change. Twelve Metric dimension entities (MMT, MOBS, IDS, BSL,
PTG, THR, PIT, RPT, PRV, ANR, COR, CSH) promoted proposed → planned:
admitted via CR-MET-001..012, allocated by CR-AR-FMWK-05, wired by
CR-AR-FMWK-09/10. MTR untouched (existing, real catalog); CON untouched
(independent create-on-content question). Patch bump v0.7.6 → v0.7.7 in
both `VERSION` and `model.version`. Carrier:
`change-requests/CR-AR-FMWK-11-dimension-lifecycle-promotion.md`.

### CR-AR-FMWK-10: Metric `measured_by` Integration Surface (root-model slice)

The CR-AR-FMWK-09 §4 follow-on: wires the metamodel's 16-type
measured/assessed integration surface (docs/metric-capability-map.md §5)
onto OpenDEAM entities. Additive: `measured_by: [MTR]` on 9 entries (DE,
OU, VS, APC, AIM, SC, TRE, RSK, CTL) + 10 governance edges (103 → 113
relationships), including the missing `ISF → MTR` edge for consistency
with its BP/CAP/SF peers. Four Core metamodel types documented out of
scope with reasons (AssessmentDimension, MaturityModel, Policy, Service).
Zero pre-existing entries, fields, or edges modified (verified
programmatically). Patch bump v0.7.5 → v0.7.6 in both `VERSION` and
`model.version`. Carrier:
`change-requests/CR-AR-FMWK-10-metric-integration-surface.md`.

### CR-AR-FMWK-09: Metric Programme Relationships (root-model slice)

The CR-AR-FMWK-05 §7 follow-on: wires the twelve Metric dimension
entities with 24 intra-capability edges (79 → 103 relationships),
translated from the canonical 23-relationship capability in
`dea-metamodel` docs/metric-capability-map.md §4 onto the existing
closed rel_type vocabulary (no expansion). Includes the
`MOBS → MOBS corrects` self-edge. Out-of-scope metamodel edges
documented with reasons. Additive only: zero entity entries and zero
pre-existing edges changed. Patch bump v0.7.4 → v0.7.5 (merge-artifact
restore via PR #25). Carrier:
`change-requests/CR-AR-FMWK-09-metric-relationships.md`.

### CR-AR-FMWK-08: Org-Wide `proposed`-Status Audit (9 Promotions)

The org-wide audit deferred by CR-AR-FMWK-06 §7: every `proposed` entity
enumerated, each `catalog_repo` checked live against GitHub (2026-10-27).
Nine promotions proposed → planned (EP, RSK, CTL, REG, SIG, EXP, TRE, MDP,
MFS) — each has an existing foundation-first catalog repo with no
`CATALOG.yaml`, the exact evidence class accepted in CR-AR-FMWK-06/07.
Nineteen remain `proposed` with reasons documented: six named-but-nonexistent
repos (CON, FR, PHR, INR, IA, KA — create-on-content), two abstract kernels
(PRC, RES), twelve metric-programme dimension entities (deferred to the
metric follow-on). Patch bump v0.7.3 → v0.7.4 in both `VERSION` and
`model.version`. Zero semantic drift verified: exactly 9 entities changed,
only `status`, relationships and terminology untouched. Carrier:
`change-requests/CR-AR-FMWK-08-org-proposed-audit.md`.

### CR-AR-FMWK-07: Skill (SKL) & Change Initiative (CHI) Status Promotion (proposed → planned)

Forward lifecycle transitions for `dea:entity-skill` (SKL) and
`dea:entity-change-initiative` (CHI), both L3, L3-people-skills-culture:
`status: proposed` → `status: planned`, one line each in
`model/allocation.entities`. Same evidence class as CR-AR-FMWK-06:
`dea-catalog-skills` and `dea-catalog-change-initiatives` both exist with
the foundation-first scaffold but no `CATALOG.yaml` and no canonical
entries — the exact `planned` state per the STRUCT-07c status↔content
contract. Completes the promotion of the entire L3-people-skills-culture
building block out of `proposed`. Patch bump v0.7.2 → v0.7.3 in both
`VERSION` and `model.version`. All other fields, the `SKL → ROL` and
`CHI → OU` relationships, and every other entity unchanged. Carrier:
`change-requests/CR-AR-FMWK-07-skl-chi-status-promotion.md`.

### CR-AR-FMWK-06: Role (ROL) Status Promotion (proposed → planned)

Forward lifecycle transition for `dea:entity-role` (ROL, L3,
L3-people-skills-culture): `status: proposed` → `status: planned`, one
line in `model/allocation.entities`. Evidence: `dea-catalog-roles` exists
with the foundation-first scaffold (README entity detail, LICENSE, NOTICE,
`metamodel-pointer.yaml`) but no `CATALOG.yaml` and no canonical Role
entries — the exact `planned` state per the STRUCT-07c status↔content
contract. Patch bump v0.7.1 → v0.7.2 in both `VERSION` and `model.version`
(forward transition = PR + patch bump, no ADR). All other ROL fields, both
ROL relationships (`SKL → ROL` required by, `ROL → AC` fulfilled by), and
every other entity unchanged. Sibling promotions (SKL, CHI) deferred to a
follow-on audit CR. Carrier:
`change-requests/CR-AR-FMWK-06-role-status-promotion.md`.

### CR-AR-FMWK-03: Entity System Cross-Reference (Architecture Framework Slice)

Architecture Framework cross-reference slice of the General Entity System institutionalisation (cross-repo cascade T7 of the umbrella programme). The Architecture Framework repo is an architecture framework (ADRs) repo; it does not contain entity records and does NOT adopt the entity-system gate. This PR records the cross-reference to `dea-governance` (DEA-ID-000 + CR-012) and enumerates the Architecture Framework repo's commitments to the General Entity System standard. D-004 clean. 118a/b/c authorship gates remain CONFORMANT.

### CR-AR-FMWK-02: Authorship Cardinal Rule (R1, R2) - Org-Wide Propagation Slice

User directive 2026-10-13: "no `Coder` / `Agent` / agent or tool names in any
authorship field of any published artifact". The CR-BP-118 cardinal rules (R1
and R2) are propagated to this repo. New blocking gate
`scripts/check_authorship.py` (CR-BP-118 / AUT-001..003), data-driven from
`reconciliation/authorship-fields.yaml` (allowlist
`{Emmanuel A. Otchere, TechNeHub Labs}`; denylist
`{Coder, Agent, Hermes, Claude, GPT, Cline, OpenAI, MiniMax, MiniMax-M3}`).
A retroactive sweep rewrites every authorship-metadata hit in the repo: 2
files, 2 textual replacements (`**Author**` in CR-AR-FMWK-01 and
`**Author:**` in ADR-0006). 0 entity content changes; 0 id changes; 0
cross-reference changes. The architecture-framework repo uses TWO field
shapes: `**Author**` (in change-requests/CR-*.md, table-row form) and
`**Author:**` (in docs/ADRs/*.md, line metadata with colon inside bold).
The registry enumerates both. CI wiring: new workflow
`.github/workflows/validate-authorship.yml` runs the gate in `--strict` mode
on every push and PR. 21/21 `test_check_authorship` pass. Carrier:
`change-requests/CR-AR-FMWK-02-authorship-cardinal-rule.md`.
