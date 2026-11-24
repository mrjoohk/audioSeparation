"""Traceability states must not overstate evidence (audit 261125 C24)."""
import importlib.util
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def tc():
    spec = importlib.util.spec_from_file_location("trace_check_mod", ROOT / "scripts" / "trace_check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_existing_files_alone_are_only_mapped(tc):
    assert tc.requirement_state("") == ("mapped", "")


@pytest.mark.parametrize("word, state", [("met", "met"), ("partial", "partially met"), ("not_met", "not met"),
                                         ("inconclusive", "inconclusive"), ("blocked", "blocked")])
def test_known_states(tc, word, state):
    assert tc.requirement_state(f"{word}: why: detail") == (state, "why: detail")


@pytest.mark.parametrize("bad", ["verified: x", "mett: x", "met", "met:", "met : x", "judged on blind5"])
def test_unknown_or_unexplained_state_is_an_error(tc, bad):
    with pytest.raises(ValueError):
        tc.requirement_state(bad)


def test_repository_map_has_no_silent_verified_claims(tc):
    reqs = yaml.safe_load((ROOT / "configs" / "traceability.yaml").read_text(encoding="utf-8"))["requirements"]
    states = {k: tc.requirement_state(r.get("status", ""))[0] for k, r in reqs.items()}
    assert "verified" not in states.values()
    # acceptance clauses that were never measured for the judged model / never run
    for rid in ("REQ-303", "REQ-305", "REQ-402"):
        assert states[rid] == "partially met", rid
    assert states["REQ-304"] == "not met" and states["REQ-405"] != "met"
