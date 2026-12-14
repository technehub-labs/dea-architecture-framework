# CR-AR-FMWK-20: Catalogue Consumer Registration and Release Fan-Out

**Owner:** Emmanuel A. Otchere  
**Author:** Emmanuel A. Otchere  
**Status:** Proposed (this PR)

## 1. Objective

Establish a deterministic, root-model-derived catalogue consumer registry and a release-triggered dispatch contract for allocation projection. The root model remains the sole source of consumer registration; this change does not create a second manually maintained catalogue list.

## 2. Consumer registration

- Derive consumers from distinct, non-null `allocation.entities[].catalog_repo` values.
- Group all allocated entity IDs by repository and dispatch exactly one event per distinct repository.
- Normalize bare repository slugs to the `technehub-labs/<repo>` namespace; preserve explicit owner/repository values.
- Sort repositories and entity IDs to make manifests and event identities deterministic.
- Reject malformed allocation entries and invalid repository identifiers rather than guessing.

## 3. Release event contract

Catalogue dispatch runs only for a published OpenDEAM release or an explicit `workflow_dispatch` replay against a published tag. The payload carries:

| Field | Meaning |
|---|---|
| `event_id` | Deterministic SHA-256 identity for this source run, model release, target repository and entity set |
| `root_model_version` | Semantic version from the tagged model |
| `root_model_ref` | Published model tag, e.g. `v0.9.3` |
| `root_model_commit_sha` | Resolved commit SHA behind the tag |
| `source_run_id` | GitHub Actions run that originated the event |
| `target_repository` | One registered consumer repository |
| `entity_ids` | Sorted entity IDs allocated to that consumer |

Event type: `opendeam-allocation-projection`.

The workflow implementation revision and the OpenDEAM model release remain separate pins. The existing metamodel notification on model pushes is retained as a separate job.

## 4. Prepared, unprepared and failed consumers

Before dispatch, the root workflow checks that the target repository exists and that its default branch contains `.github/workflows/opendeam-projection.yml`.

- `dispatched`: receiver exists and GitHub accepted the repository-dispatch event (HTTP 204).
- `unprepared`: repository exists but has not installed the agreed receiver workflow. This is reported explicitly and does not masquerade as success.
- `missing`: a model allocation names a repository that GitHub cannot resolve. This is a blocking registration defect.
- `failed`: repository/receiver lookup or dispatch returned an unexpected response. This is blocking and remains visible for retry.

A JSON report is retained as a workflow artifact for each dispatch run. A manual replay against the same published tag creates a new source-run identity and can retry partial failures. Consumer receivers must use the event identity and generated-output comparison to remain idempotent.

## 5. Responsibility boundaries

- OpenDEAM owns allocation and lifecycle and derives the registered consumer set.
- The root repository dispatches events and records dispatch outcomes; it does not write into catalogue repositories.
- Each catalogue repository owns its receiver, generated `metamodel-pointer.yaml`, catalogue-owned metadata and generated `CATALOG.yaml`.
- The existing `project_catalogue_allocation.py` remains the canonical pointer projector.
- The metamodel repository remains responsible for the normative OpenDEA metamodel release and viewer graph. Its `metamodel_version` is not the OpenDEAM root-model version.
- Actor–Role fulfilment remains separate under `dea-metamodel#222`.

## 6. Verification

- Unit tests cover consumer grouping, deterministic event identity, prepared/unprepared handling and missing repositories.
- Model CI runs the dispatch-contract tests.
- No root-model semantic content or `VERSION` change is included.
- End-to-end consumer regeneration is completed when a catalogue installs the receiver and submits its generated projection PR; unprepared consumers remain explicitly visible until onboarded.
