# Change Requests

This directory tracks formal change requests for `technehub-labs/dea-architecture-framework`.

| CR | Title | Status | Notes |
|---|---|---|---|
| [CR-AR-FMWK-20](CR-AR-FMWK-20-catalogue-consumer-fanout.md) | Catalogue Consumer Registration and Release Fan-Out | Proposed (this PR) | Derives consumers from root allocations; dispatches one versioned event per prepared catalogue on release publication; records dispatched, unprepared, missing and failed outcomes; supports replay against a published tag. No model semantics/version change. |
| [CR-AR-FMWK-19](CR-AR-FMWK-19-independent-consumer-release-pin-validation.md) | Independent Consumer Release-Pin Validation | Merged (PR #40) | Consumer pointer version, checked-out model ref/version, and current approved OpenDEAM VERSION must agree. Older pins require a reviewed, expiring exception file. No root-model version change. |
| [CR-AR-FMWK-18](CR-AR-FMWK-18-explicit-orthogonal-dimension-allocation.md) | Explicit Orthogonal Dimension Allocation | Merged (PR #39) | Adds explicit allocator identity to all 14 dimension-allocated entities: CON → semantic-dimension; MTR and twelve measurement-programme entities → measurement-dimension. Schema and validator reject missing, unknown, or layer-inappropriate values. PATCH 0.9.2 → 0.9.3. |
| [CR-AR-FMWK-17](CR-AR-FMWK-17-role-status-promotion.md) | Role Status Promotion (ROL) | Merged (PR #36) | Promotes dea:entity-role from planned to existing after 1,252 canonical Role records were published. PATCH 0.9.1 → 0.9.2. |
| [CR-AR-FMWK-03](CR-AR-FMWK-03-entity-system-cross-reference.md) | Entity System Cross-Reference (Architecture Framework) | Merged (PR #16, commit 2acdd97) | Architecture Framework cross-reference slice of the General Entity System institutionalisation. |
| [CR-AR-FMWK-04](CR-AR-FMWK-04-information-system-entity-allocation.md) | Information Systems Entity Allocation and Relationship Integration | Historical | Adds the four Digital Profile entities and relationship vocabulary. |
| [CR-AR-FMWK-10](CR-AR-FMWK-10-metric-integration-surface.md) | Metric measured_by Integration Surface | Historical | Wires the metamodel integration surface onto OpenDEAM entities. |
| [CR-AR-FMWK-14](CR-AR-FMWK-14-con-promotion.md) | Concept Status Promotion | Historical | Corrects Concept allocation status evidence. |
| [CR-AR-FMWK-15](CR-AR-FMWK-15-information-model-allocation.md) | Information Model Entity Allocation | Historical | Allocates Information Model. |
| [CR-AR-FMWK-16](CR-AR-FMWK-16-stakeholder-status-promotion.md) | Stakeholder Status Promotion | Historical | Promotes Stakeholder lifecycle after catalogue publication. |
|}
