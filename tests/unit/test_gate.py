"""Release gate must never pass on missing evidence (audit 261125 C17, C18; EXP-F-01, EXP-F-02)."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

from evaluation.gate import decide, load_rules, report_markdown

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "configs" / "decision_rules.yaml"


def _sessions(n=30, cand=0.60, base=0.80, unp=0.85, der=0.3):
    out = {}
    for i in range(n):
        e = 0.001 * (i % 5)
        out[f"s{i}"] = {"fixed_baseline": {"wer": base + e, "cpwer": base + e, "der": 0.6},
                        "candidate": {"wer": cand + e, "cpwer": cand + e, "der": der},
                        "unprocessed": {"wer": unp + e, "cpwer": unp + e, "der": 0.8}}
    return out


def _cond(s):
    return {k: "room" for k in s}


@pytest.fixture()
def rules():
    return load_rules(str(RULES))


def test_complete_improvement_still_passes(rules):
    s = _sessions()
    d = decide(rules, s, "candidate", _cond(s))
    assert d["verdict"] == "pass" and d["regression"]["verdict"] == "pass"


def test_no_rules_is_inconclusive():
    assert decide({}, {}, "c")["verdict"] == "inconclusive"


@pytest.mark.parametrize("bad", [float("nan"), float("inf")])
def test_non_finite_values_never_pass(rules, bad):
    for role in ("candidate", "fixed_baseline"):
        s = _sessions()
        s["s3"][role]["wer"] = s["s3"][role]["cpwer"] = bad
        d = decide(rules, s, "candidate", _cond(s))
        assert d["verdict"] == "inconclusive" and d["regression"]["verdict"] == "inconclusive"
    s = _sessions()
    for v in s.values():                                          # inf - inf = nan used to pass
        v["candidate"]["wer"] = v["fixed_baseline"]["wer"] = float("inf")
    assert decide(rules, s, "candidate", _cond(s))["regression"]["verdict"] == "inconclusive"


def test_missing_candidate_session_never_passes(rules):
    s = _sessions()
    del s["s7"]["candidate"]                                      # e.g. the hard session was dropped
    d = decide(rules, s, "candidate", _cond(s))
    assert d["verdict"] == "inconclusive"
    assert d["comparisons"][0]["incomplete_sessions"] == ["s7"]
    assert d["regression"]["incomplete_sessions"] == ["s7"]


def test_missing_session_does_not_hide_a_failure(rules):
    s = _sessions(cand=0.90)
    del s["s7"]["candidate"]
    assert decide(rules, s, "candidate", _cond(s))["verdict"] == "fail"


def test_zero_reference_still_needs_min_sessions(rules):
    s = {k: {r: {"wer": 0.0, "cpwer": 0.0, "der": 0.0} for r in ("candidate", "fixed_baseline", "unprocessed")}
         for k in ("a",)}
    d = decide(rules, s, "candidate", _cond(s))
    assert {c["verdict"] for c in d["comparisons"]} == {"inconclusive"}
    assert d["regression"]["verdict"] == "inconclusive" and d["verdict"] == "inconclusive"


def test_regression_needs_condition_labels(rules):
    s = _sessions()
    d = decide(rules, s, "candidate")                             # "any condition" cannot be judged on one average
    assert d["regression"]["verdict"] == "inconclusive" and "condition" in d["regression"]["reason"]
    c = _cond(s)
    del c["s0"]
    assert decide(rules, s, "candidate", c)["regression"]["unlabelled_sessions"] == ["s0"]
    assert decide(rules, s, "candidate", c)["verdict"] == "inconclusive"


def test_one_bad_condition_fails_even_if_the_average_improves(rules):
    s = _sessions()
    c = _cond(s)
    c["s0"] = "other-room"
    s["s0"]["candidate"]["wer"] = s["s0"]["fixed_baseline"]["wer"] + 0.36
    d = decide(rules, s, "candidate", c)
    assert d["regression"]["verdict"] == "fail" and d["verdict"] == "fail"


def test_rules_file_is_checked_and_identified(tmp_path, rules):
    import yaml
    assert len(rules["_sha256"]) == 64
    assert decide(rules, _sessions(), "candidate")["rules_sha256"] == rules["_sha256"]
    raw = yaml.safe_load(RULES.read_text(encoding="utf-8"))
    for mutate in (lambda r: r.update(regresion=r.pop("regression")), lambda r: r.pop("uncertainty"),
                   lambda r: r.update(comparisons=[]), lambda r: r["comparisons"][0].pop("max_change"),
                   lambda r: r["comparisons"][0].update(kind="percent"), lambda r: r.update(status="aproved")):
        bad = json.loads(json.dumps(raw, default=str))
        mutate(bad)
        p = tmp_path / "r.yaml"
        p.write_text(yaml.safe_dump(bad), encoding="utf-8")
        with pytest.raises(ValueError):
            load_rules(str(p))


def test_report_shows_why_it_was_withheld(rules):
    s = _sessions()
    del s["s7"]["candidate"]
    md = report_markdown(decide(rules, s, "candidate"))
    assert "INCONCLUSIVE" in md and "s7" in md and "condition" in md


# --- CLI ---------------------------------------------------------------------------

@pytest.fixture(scope="module")
def cli():
    spec = importlib.util.spec_from_file_location("release_gate_cli", ROOT / "scripts" / "release_gate.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _comparison(tmp_path, n_sess=24, n_scene=3, drop=None, meta=None):
    rows = []
    for s in range(n_sess):
        for k in range(n_scene):
            for name, v in (("unprocessed", 0.85), ("base", 0.80), ("cand", 0.60)):
                if drop and drop(s, k, name):
                    continue
                x = v + 0.001 * ((s + k) % 5)
                rows.append({"scene_id": f"MTG_{s:03d}_{k:03d}", "system": name, "wer": x, "cpwer": x, "der": x})
    p = tmp_path / "comparison.json"
    p.write_text(json.dumps({"rows": rows, "meta": meta or {}}), encoding="utf-8")
    return p


def _run(cli, tmp_path, monkeypatch, comparison, *extra):
    monkeypatch.setattr(sys, "argv", ["release_gate.py", "--comparison", str(comparison), "--candidate", "cand",
                                      "--fixed-baseline", "base", "--out", str(tmp_path / "gate"), *extra])
    code = cli.main()
    return code, json.loads((tmp_path / "gate" / "gate.json").read_text(encoding="utf-8"))


def _conditions(tmp_path, n_sess=24):
    p = tmp_path / "cond.json"
    p.write_text(json.dumps({f"MTG_{s:03d}": f"room{s % 2}" for s in range(n_sess)}), encoding="utf-8")
    return str(p)


def test_cli_counts_sessions_not_scenes(cli, tmp_path, monkeypatch):
    code, d = _run(cli, tmp_path, monkeypatch, _comparison(tmp_path, n_sess=8, n_scene=5))   # 40 scenes, 8 sessions
    assert d["comparisons"][0]["n_sessions"] == 8 and d["verdict"] == "inconclusive"
    assert code == cli.EXIT_INCONCLUSIVE != 2                       # 2 is argparse's usage error


def test_cli_passes_with_labelled_sessions(cli, tmp_path, monkeypatch):
    code, d = _run(cli, tmp_path, monkeypatch, _comparison(tmp_path), "--conditions", _conditions(tmp_path))
    assert code == 0 and d["verdict"] == "pass" and d["regression"]["conditions"][0]["n_sessions"] == 12


def test_cli_scene_missing_for_one_system_is_not_averaged_away(cli, tmp_path, monkeypatch):
    c = _comparison(tmp_path, drop=lambda s, k, n: s == 2 and k == 1 and n == "cand")
    code, d = _run(cli, tmp_path, monkeypatch, c, "--conditions", _conditions(tmp_path))
    assert code == cli.EXIT_INCONCLUSIVE and d["comparisons"][0]["incomplete_sessions"] == ["MTG_002"]


def test_cli_rejects_conditions_that_match_no_session(cli, tmp_path, monkeypatch):
    p = tmp_path / "cond.json"
    p.write_text(json.dumps({"MTG_000_000": "room"}), encoding="utf-8")      # scene id, not session id
    with pytest.raises(SystemExit) as ei:
        _run(cli, tmp_path, monkeypatch, _comparison(tmp_path), "--conditions", str(p))
    assert ei.value.code == 2


def test_cli_blind_comparison_needs_the_frozen_checkpoint(cli, tmp_path, monkeypatch):
    c = _comparison(tmp_path, meta={"frozen_sha256": "ab" * 32})
    for extra in ((), ("--blind-checkpoint", "cd" * 32)):
        with pytest.raises(SystemExit) as ei:
            _run(cli, tmp_path, monkeypatch, c, *extra)
        assert ei.value.code == 2
    code, d = _run(cli, tmp_path, monkeypatch, c, "--blind-checkpoint", "ab" * 32, "--conditions", _conditions(tmp_path))
    assert code == 0 and d["blind_checkpoint"] == "ab" * 32
    with pytest.raises(SystemExit):                                  # flag given, but the rows are not a blind run
        _run(cli, tmp_path, monkeypatch, _comparison(tmp_path), "--blind-checkpoint", "ab" * 32)
