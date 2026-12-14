# CR-AR-FMWK-19: Independent Consumer Release-Pin Validation

| Field | Value |
|---|---|
| **CR** | CR-AR-FMWK-19 |
| **Title** | Independent Consumer Release-Pin Validation |
| **Status** | Proposed (this PR) |
| **Scope** | Reusable consumer validation workflow and validator |
| **Depends on** | CR-AR-FMWK-18; issue #38 |
| **Model version** | No model version change |
| **Date** | 2026-12-14 |

## 1. Context

The existing reusable workflow checks out the model ref supplied by a consumer and validates its pointer against that model. It does not independently establish whether the supplied ref is the current approved OpenDEAM release. A consumer can therefore keep both its pointer and workflow input on the same old release and pass validation despite current root-model drift.

## 2. Decision

The reusable workflow checks out two distinct sources: (1) the consumer-selected immutable model tag for allocation comparison, and (2) current OpenDEAM `main`, used only as release authority through its `VERSION` file.

The validator requires `metamodel.version`, the checked-out model's `model.version` and immutable `model_ref`, and the current approved version in root `VERSION` to agree. A pointer and workflow ref that agree with each other but are older than the approved version fail.

## 3. Governed exception path

A consumer intentionally held on an older release may add `.opendeam-pin-exception.yaml` to its own repository. The file must be reviewed as part of a consumer-repository PR and contain:

- `model_version`: exact older pin, e.g. `v0.9.2`;
- `reason`: why migration cannot yet occur;
- `approved_by`: accountable approving authority;
- `expires_on`: ISO date after which the exception fails;
- `change_reference`: governed CR, ADR, or issue reference.

The exception applies only to that exact version. It does not permit a pointer/ref mismatch, a newer-than-approved model, or an expired exception. Absence of an exception means stale pins fail.

## 4. Validation

Tests cover current-release success; pointer/ref mismatch; both pointer and workflow ref stale; and missing, valid, expired, mismatched, and incomplete exceptions.

## 5. Boundaries

This CR does not update any catalogue pointer, `CATALOG.yaml`, reusable workflow caller, metamodel release, or model content. The Role consumer will be migrated after this contract lands, using a separate governed catalogue change. Root-model allocation and lifecycle authority remain unchanged.