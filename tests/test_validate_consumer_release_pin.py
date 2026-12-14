"""Tests for independent consumer release-pin validation."""

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_consumer import check_release_pin

def model(version="0.9.3"):
    return {"model": {"version": version}}

def pointer(version="v0.9.3"):
    return {"metamodel": {"version": version}}

def exception(version="v0.9.2", expires="2027-01-31"):
    return {"model_version": version, "reason": "Controlled migration window.", "approved_by": "Architecture Model Owner", "expires_on": expires, "change_reference": "CR-CATALOG-EXAMPLE-01"}

def test_current_release_requires_matching_pointer_and_workflow_ref():
    assert check_release_pin(model(), pointer(), "v0.9.3", "0.9.3", today=date(2026, 12, 14)) == []

def test_pointer_and_workflow_both_stale_are_rejected():
    errors = check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", today=date(2026, 12, 14))
    assert any("stale pin" in error for error in errors)

def test_stale_pointer_with_current_model_ref_is_rejected():
    errors = check_release_pin(model(), pointer("v0.9.2"), "v0.9.3", "0.9.3", today=date(2026, 12, 14))
    assert any("pointer version" in error for error in errors)

def test_workflow_ref_must_match_checked_out_model():
    errors = check_release_pin(model(), pointer(), "v0.9.2", "0.9.3", today=date(2026, 12, 14))
    assert any("workflow model_ref" in error for error in errors)

def test_older_pin_requires_exception():
    errors = check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", today=date(2026, 12, 14))
    assert any("governed pin exception" in error for error in errors)

def test_valid_unexpired_exception_allows_exact_older_pin():
    assert check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", exception(), today=date(2026, 12, 14)) == []

def test_expired_exception_is_rejected():
    errors = check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", exception(expires="2026-12-13"), today=date(2026, 12, 14))
    assert any("expired" in error for error in errors)

def test_exception_for_different_pin_is_rejected():
    errors = check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", exception(version="v0.9.1"), today=date(2026, 12, 14))
    assert any("does not match consumer pin" in error for error in errors)

def test_incomplete_exception_is_rejected():
    errors = check_release_pin(model("0.9.2"), pointer("v0.9.2"), "v0.9.2", "0.9.3", {"model_version": "v0.9.2"}, today=date(2026, 12, 14))
    assert any("missing required fields" in error for error in errors)
