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

Strengthens the reusable consumer workflow so pointer version, checked-out model version, and workflow model_ref must agree, and the pinned release must equal the current approved OpenDEAM VERSION on main. A deliberately older pin is accepted only through an explicit, reviewed, expiring .opendeam-pin-exception.yaml carrying the pinned version, reason, approver, expiry date, and change reference. Adds unit tests for stale matching pins, mismatched pointer/ref, invalid and expired exceptions, and current-release success. No model semantics or model version change.

### CR-AR-FMWK-18: Explicit Orthogonal Dimension Allocation

Makes the owning orthogonal allocator explicit on every dimension-allocated entity: CON uses semantic-dimension; MTR and the twelve measurement-programme entities use measurement-dimension. Extends the allocation schema and model validator to require the field for dimension entities, reject it on layer-allocated entities, and resolve every value against architecture.orthogonal_allocators. Adds negative controls for missing and unknown allocator IDs. This clarifies existing allocator semantics established by ADR-0002 D1 and ADR-0004 D2; no new allocator or entity reallocation is introduced. PATCH 0.9.2 to 0.9.3.

### CR-AR-FMWK-17: Role Status Promotion (ROL)

Promotes dea:entity-role from planned to existing. The Role catalogue now publishes 1,252 canonical records (dea-catalog-roles PR #46 merged), so the root-model lifecycle no longer reflects a merely planned catalogue. This is a one-line forward lifecycle transition under ADR-0002 D5; no ADR is required. PATCH VERSION/model.version 0.9.1 to 0.9.2. The consumer pointer is regenerated through the existing fan-out chain, never hand-edited.

### CR-AR-FMWK-16: Stakeholder Status Promotion (SH)

One-line promotion scaffold -> existing for dea:entity-stakeholder: the Stakeholders catalog landed its first canonical tranche on 2026-11-08 (11 records — 3 organisation/governance/community capacities + 8 regulators one-to-one with the regulations catalog's eight active records; dea-catalog-stakeholders CR-CATALOG-STRUCT-14, PR #17, all five workflows green), resolving the check_catalog_index_matches_model stale-scaffold warning. ADR-0002 D5 forward transition — PR-only, no ADR. VERSION/model.version PATCH 0.9.0 -> 0.9.1 (CR-AR-FMWK-14 one-line-promotion precedent). Companion metamodel promotion CR-MET-021.

