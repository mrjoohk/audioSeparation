"""
Re-judge the stored blind4 / blind5 rows with the corrected gate (audit 261125 C17, C18, EXP-F-25).

    .venv/Scripts/python.exe scripts/recheck_blind_verdicts.py

Pure post-processing of ``reports/experiments/blind*/eval/comparison.json``: no audio is
read, no model is run and no blind set is reopened.  The original ``result.json`` files
are not changed.  Writes ``reports/experiments/blind_recheck_261125/summary.json`` with

* ``as_counted``      the sessions that were judged originally, corrected gate;
* ``unique_pairs``    scenes that repeat the same two windows in the other order removed,
                      and only sessions that keep >= 10 scenes (needs the scene manifests
                      under data/external/work; skipped when they are not on disk);
* ``room_regression`` REQ-405 with the recording room as condition.  Reference only: the
                      condition axes are not part of the approved rules.
"""
from __future__ import annotations

import csv
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
EXP = ROOT / "reports" / "experiments"
WORK = ROOT / "data" / "external" / "work"
MIN_SCENES = 10
SETS = {
    "blind4": ("blind4_notsofar", "real_sessions_blind4_notsofar.csv", "blind4_index.json", None),
    "blind5": ("blind5_notsofar", "real_sessions_blind5_notsofar.csv", "v4_index.json", "blind5"),
}


def _runner():
    spec = importlib.util.spec_from_file_location("run_real", ROOT / "scripts" / "run_real_data_experiments.py")
    mod = importlib.util.module_from_spec(spec)
    argv, sys.argv = sys.argv, ["x"]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.argv = argv
    return mod


def session_of(scene_id: str) -> str:
    return scene_id.rsplit("_", 1)[0]


def duplicate_scenes(index: dict, sessions) -> dict:
    """session -> scene ids whose (unordered) window pair already occurred in that session."""
    out = {}
    for s in sessions:
        seen, dup = set(), []
        for rec in index[s]:
            m = json.loads(Path(rec["manifest"]).read_text(encoding="utf-8"))
            pair = frozenset((w["speaker"], w["t0"]) for w in m["provenance"]["windows"])
            if pair in seen:
                dup.append(m["scene_id"])
            seen.add(pair)
        out[s] = dup
    return out


def brief(gate: dict, verdict: dict, n_sessions: int) -> dict:
    keys = ("n_sessions", "candidate_mean", "reference_mean", "change", "paired_diff_ci95", "verdict", "reason")
    return {
        "n_sessions": n_sessions,
        "REQ-303_si_sdri_clause": {k: verdict["REQ-303"][k] for k in ("mean_diff", "ci95", "verdict", "not_covered")},
        "REQ-305_cpwer_clause": verdict["REQ-305"]["verdict"],
        "REQ-402_cpwer_der_rules": verdict["REQ-402"]["verdict"],
        "REQ-405": {k: gate["regression"][k] for k in ("verdict", "reason", "conditions")},
        "comparisons": {c["id"]: {k: c.get(k) for k in keys} for c in gate["comparisons"]},
        "rules_sha256": gate["rules_sha256"],
    }


def main() -> int:
    rr = _runner()
    out = {"note": __doc__.strip().splitlines()[0], "min_scenes_per_session": MIN_SCENES}
    for name, (folder, registry, index_name, part) in SETS.items():
        res = json.loads((EXP / folder / "result.json").read_text(encoding="utf-8"))
        rep = json.loads((EXP / folder / "eval" / "comparison.json").read_text(encoding="utf-8"))
        if rep["meta"]["frozen_sha256"] != res["frozen_sha256"]:
            raise SystemExit(f"{name}: comparison.json does not belong to result.json")
        rows, sessions, cand, base = rep["rows"], res["sessions"], res["candidate"], res["baseline"]
        with open(ROOT / "configs" / registry, encoding="utf-8-sig", newline="") as fh:
            room = {r["session_id"].removeprefix("nsf-"): r["room_id"] for r in csv.DictReader(fh)}
        d = {"candidate": cand, "baseline": base, "frozen_sha256": res["frozen_sha256"],
             "original_verdict": {k: v["verdict"] for k, v in res["verdict"].items()}}
        gate, verdict, _ = rr.blind4_verdict(rows, sessions, cand, base)
        d["as_counted"] = brief(gate, verdict, len(sessions))
        gate_r, _, _ = rr.blind4_verdict(rows, sessions, cand, base, conditions={s: room[s] for s in sessions})
        d["room_regression"] = {"status": "reference only (condition axes not approved)",
                                "verdict": gate_r["regression"]["verdict"],
                                "conditions": gate_r["regression"]["conditions"]}
        d["plain_wer_vs_unprocessed"] = rr.session_paired(rows, cand, "unprocessed", "wer")
        idx_path = WORK / index_name
        if idx_path.exists():
            index = json.loads(idx_path.read_text(encoding="utf-8"))
            dup = duplicate_scenes(index[part] if part else index, sessions)
            drop = {x for v in dup.values() for x in v}
            kept = [r for r in rows if r["scene_id"] not in drop]
            n = {s: len({r["scene_id"] for r in kept if session_of(r["scene_id"]) == s}) for s in sessions}
            keep = [s for s in sessions if n[s] >= MIN_SCENES]
            kept = [r for r in kept if session_of(r["scene_id"]) in set(keep)]
            g, v, _ = rr.blind4_verdict(kept, keep, cand, base)
            d["unique_pairs"] = {"n_scenes_before": len({r["scene_id"] for r in rows}), "n_duplicates": len(drop),
                                 "n_scenes": len({r["scene_id"] for r in kept}),
                                 "dropped_sessions": {s: n[s] for s in sessions if n[s] < MIN_SCENES},
                                 **brief(g, v, len(keep))}
        else:
            d["unique_pairs"] = {"skipped": f"{index_name} not on disk"}
        out[name] = d
    dst = EXP / "blind_recheck_261125"
    dst.mkdir(parents=True, exist_ok=True)
    (dst / "summary.json").write_text(json.dumps(out, indent=1, default=lambda x: float(x) if isinstance(
        x, np.floating) else str(x)) + "\n", encoding="utf-8")
    for name in SETS:
        d = out[name]
        print(name, d["original_verdict"])
        for k in ("as_counted", "unique_pairs"):
            x = d[k]
            if "skipped" in x:
                print(" ", k, x)
                continue
            print(" ", k, x["n_sessions"], "sessions", {q: x[q] for q in ("REQ-305_cpwer_clause", "REQ-402_cpwer_der_rules")},
                  "303:", x["REQ-303_si_sdri_clause"]["verdict"], round(x["REQ-303_si_sdri_clause"]["mean_diff"], 2),
                  "405:", x["REQ-405"]["verdict"], x["REQ-405"]["reason"])
            print("    ", {c: (None if v["change"] is None else round(v["change"], 3), v["verdict"], v["reason"])
                           for c, v in x["comparisons"].items()})
        print("  rooms", d["room_regression"]["verdict"],
              [(c["condition"], c["n_sessions"], round(c["degradation_pp"], 1)) for c in d["room_regression"]["conditions"]])
        print("  plain WER vs unprocessed", d["plain_wer_vs_unprocessed"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
