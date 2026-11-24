"""
Release / candidate decision engine (REQ-405; audit F-06; design §6.2).

Rules come from ``configs/decision_rules.yaml``.  Inputs are per-session
metrics for each system on the same sessions, optionally with a condition
label per session (room type, SNR band, device …).

Verdict per rule: "pass" / "fail" / "inconclusive"; overall "fail" if any rule
fails, else "inconclusive" if any rule is inconclusive, else "pass".  While the
rules file has ``status: proposed`` the verdict is marked advisory.

Missing evidence never passes (audit 261125 C17):
* no evaluated rule, fewer than ``min_sessions`` sessions, a session without a
  finite value for every system a rule compares, or (regression) a session
  without a condition label → at best "inconclusive";
* ``load_rules`` rejects unknown or missing keys, so a typo cannot drop a rule.

Boundary conventions (fixed here, see design §6.2):
* comparison rules pass when change <= max_change (equality passes);
* regression fails when degradation >= max_condition_degradation_pp
  (REQ-405 acceptance: a 0.5 % WER regression must fail).
"""
from __future__ import annotations

import json
import math
from typing import Dict, List, Mapping, Optional, Sequence

import numpy as np

from evaluation.compare import paired_bootstrap


_TOP_KEYS = {"version", "status", "approved_by", "approved_at", "amendments", "comparisons", "regression",
             "uncertainty", "diagnostic_only"}
_REQUIRED_TOP = ("status", "comparisons", "regression", "uncertainty")
_RULE_KEYS = {"id", "metric", "reference", "kind", "max_change", "zero_reference"}
_REGRESSION_KEYS = {"metric", "reference", "max_condition_degradation_pp"}
_KINDS = ("absolute_pp", "relative")
_STATUSES = ("proposed", "approved")


def check_rules(rules: Mapping) -> None:
    """Raise ValueError unless the rules file is complete and has no unknown keys."""
    if not isinstance(rules, Mapping):
        raise ValueError("decision rules must be a mapping")
    unknown = sorted(set(rules) - _TOP_KEYS)
    missing = [k for k in _REQUIRED_TOP if not rules.get(k)]
    if unknown or missing:
        raise ValueError(f"decision rules: unknown keys {unknown}, missing or empty keys {missing}")
    if rules["status"] not in _STATUSES:
        raise ValueError(f"decision rules: status {rules['status']!r} not in {_STATUSES}")
    for r in rules["comparisons"]:
        if set(r) != _RULE_KEYS:
            raise ValueError(f"comparison {r.get('id')!r}: keys differ from {sorted(_RULE_KEYS)}: {sorted(r)}")
        if r["kind"] not in _KINDS:
            raise ValueError(f"comparison {r['id']!r}: kind {r['kind']!r} not in {_KINDS}")
    if set(rules["regression"]) != _REGRESSION_KEYS:
        raise ValueError(f"regression: keys differ from {sorted(_REGRESSION_KEYS)}: {sorted(rules['regression'])}")
    if "min_sessions" not in rules["uncertainty"]:
        raise ValueError("uncertainty: min_sessions is missing")


def load_rules(path: str) -> dict:
    """Read and check a rules file; ``_sha256`` identifies exactly which rules were applied."""
    import hashlib
    import yaml
    with open(path, "rb") as fh:
        raw = fh.read()
    rules = yaml.safe_load(raw.decode("utf-8"))
    check_rules(rules)
    # hash of the LF text, so a CRLF checkout of the same rules has the same id
    rules["_sha256"] = hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()
    return rules


def _finite(value) -> bool:
    return isinstance(value, (int, float, np.floating, np.integer)) and math.isfinite(value)


def _paired_sessions(sessions, candidate: str, ref_sys: str, metric: str):
    """(sessions with finite values for both systems, the other sessions)."""
    ok, bad = [], []
    for s, v in sessions.items():
        good = all(_finite((v.get(name) or {}).get(metric)) for name in (candidate, ref_sys))
        (ok if good else bad).append(s)
    return ok, bad


def _incomplete_reason(bad, n_total) -> str:
    shown = ", ".join(map(str, bad[:5])) + (", ..." if len(bad) > 5 else "")
    return f"{len(bad)} of {n_total} sessions without finite values for both systems: {shown}"


def _change(kind: str, cand: float, ref: float) -> Optional[float]:
    if kind == "absolute_pp":
        return (cand - ref) * 100.0
    if kind == "relative":
        return None if ref == 0 else (cand - ref) / ref
    raise ValueError(kind)


def evaluate_rule(rule: Mapping, sessions: Mapping[str, Mapping[str, Mapping[str, float]]],
                  candidate: str, unc: Mapping) -> dict:
    """sessions: session_id -> system -> metric -> value (rates in [0, 1])."""
    metric, ref_sys = rule["metric"], rule["reference"]
    common, bad = _paired_sessions(sessions, candidate, ref_sys, metric)
    out = {"id": rule["id"], "metric": metric, "reference": ref_sys, "n_sessions": len(common),
           "incomplete_sessions": bad}

    def finish(verdict, reason=None):
        # every rule must hold on the same, complete set of sessions: dropping sessions
        # can hide a failure, so it can never be a pass
        if verdict == "pass" and bad:
            verdict, reason = "inconclusive", _incomplete_reason(bad, len(sessions))
        out["verdict"] = verdict
        if reason:
            out["reason"] = reason
        return out

    if not common:
        return finish("inconclusive", "no common sessions")
    c = float(np.mean([sessions[s][candidate][metric] for s in common]))
    r = float(np.mean([sessions[s][ref_sys][metric] for s in common]))
    out.update(candidate_mean=c, reference_mean=r)
    out["change"] = change = _change(rule["kind"], c, r) if r != 0 else None
    if len(common) < int(unc.get("min_sessions", 0)):
        return finish("inconclusive", f"{len(common)} < min_sessions {unc['min_sessions']}")
    if r == 0:
        zr = rule.get("zero_reference", "candidate_must_be_zero")
        if zr == "candidate_must_be_zero":
            ok = c == 0
        elif zr.startswith("absolute_pp_max_"):
            ok = (c - r) * 100 <= float(zr.rsplit("_", 1)[1])
        else:
            raise ValueError(zr)
        return finish("pass" if ok else "fail", f"zero reference ({zr})")
    ok = change <= float(rule["max_change"])
    diffs = [sessions[s][candidate][metric] - sessions[s][ref_sys][metric] for s in common]
    mean, lo, hi = paired_bootstrap(diffs, n=int(unc.get("n_resamples", 2000)),
                                    confidence=float(unc.get("confidence", 0.95)))
    out["paired_diff_ci95"] = [lo, hi]
    if ok and unc.get("require_ci_upper_below_zero") and not hi < 0:
        return finish("inconclusive", "improvement not significant (CI upper >= 0)")
    return finish("pass" if ok else "fail")


def evaluate_regression(reg: Mapping, sessions, conditions: Mapping[str, str], candidate: str,
                        unc: Optional[Mapping] = None) -> dict:
    """No condition may degrade by the threshold or more (design §6.2).

    ``conditions`` maps every session to its condition.  Without labels the rule
    cannot be judged: one overall average may hide a failing condition.
    """
    metric, ref_sys = reg["metric"], reg["reference"]
    thr = float(reg["max_condition_degradation_pp"])
    common, bad = _paired_sessions(sessions, candidate, ref_sys, metric)
    unlabelled = [s for s in sessions if s not in conditions]
    by_cond: Dict[str, List[float]] = {}
    for s in common:
        v = sessions[s]
        by_cond.setdefault(conditions.get(s, "(unlabelled)" if conditions else "all"), []).append(
            (v[candidate][metric] - v[ref_sys][metric]) * 100.0)
    rows = []
    worst = None
    for cond, d in sorted(by_cond.items()):
        deg = float(np.mean(d))
        failed = deg >= thr
        rows.append({"condition": cond, "n_sessions": len(d), "degradation_pp": deg, "fails": failed})
        worst = deg if worst is None else max(worst, deg)
    min_sessions = int((unc or {}).get("min_sessions", 0))
    withheld = []
    if not rows:
        withheld.append("no common sessions")
    elif len(common) < min_sessions:
        withheld.append(f"{len(common)} < min_sessions {min_sessions}")
    if withheld:
        verdict = "inconclusive"
    else:
        verdict = "fail" if any(r["fails"] for r in rows) else "pass"
    if bad:
        withheld.append(_incomplete_reason(bad, len(sessions)))
    if unlabelled:
        withheld.append(f"no condition label for {len(unlabelled)} of {len(sessions)} sessions")
    if verdict == "pass" and withheld:
        verdict = "inconclusive"
    reason = "; ".join(withheld) or None
    return {"metric": metric, "reference": ref_sys, "threshold_pp": thr, "rule": "fail if degradation >= threshold",
            "conditions": rows, "worst_degradation_pp": worst, "n_sessions": len(common),
            "incomplete_sessions": bad, "unlabelled_sessions": unlabelled, "verdict": verdict, "reason": reason}


def decide(rules: Mapping, sessions, candidate: str, conditions: Optional[Mapping[str, str]] = None) -> dict:
    unc = rules.get("uncertainty", {})
    results = [evaluate_rule(r, sessions, candidate, unc) for r in rules.get("comparisons", [])]
    reg = evaluate_regression(rules["regression"], sessions, conditions or {}, candidate, unc) \
        if rules.get("regression") else None
    verdicts = [r["verdict"] for r in results] + ([reg["verdict"]] if reg else [])
    overall = "fail" if "fail" in verdicts else (
        "inconclusive" if not verdicts or "inconclusive" in verdicts else "pass")
    return {
        "candidate": candidate,
        "verdict": overall,
        "advisory": rules.get("status") != "approved",
        "rules_version": rules.get("version"), "rules_status": rules.get("status"),
        "rules_sha256": rules.get("_sha256"),
        "comparisons": results, "regression": reg,
    }


def report_markdown(decision: Mapping) -> str:
    lines = [f"# Release gate: {decision['candidate']} → **{decision['verdict'].upper()}**", ""]
    if decision["advisory"]:
        lines += [f"> Rules status `{decision['rules_status']}`: thresholds are not approved; verdict is advisory.", ""]
    lines += ["| Rule | Metric | vs | n | change | verdict | note |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for r in decision["comparisons"]:
        ch = r.get("change")
        lines.append(f"| {r['id']} | {r['metric']} | {r['reference']} | {r['n_sessions']} | "
                     f"{'—' if ch is None else f'{ch:.3f}'} | {r['verdict']} | {r.get('reason', '')} |")
    reg = decision.get("regression")
    if reg:
        lines += ["", f"Regression ({reg['metric']} vs {reg['reference']}, {reg['rule']}, threshold {reg['threshold_pp']} pp): "
                  f"**{reg['verdict']}**" + (f" ({reg['reason']})" if reg.get("reason") else ""), "", "| Condition | n | degradation (pp) | fails |", "| --- | --- | --- | --- |"]
        for c in reg["conditions"]:
            lines.append(f"| {c['condition']} | {c['n_sessions']} | {c['degradation_pp']:.3f} | {c['fails']} |")
    return "\n".join(lines) + "\n"
