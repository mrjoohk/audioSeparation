"""
Release gate for CI (REQ-405).

    .venv/Scripts/python.exe scripts/release_gate.py --comparison <comparison.json> \
        --candidate M2_aug_coral --fixed-baseline M0_baseline --unprocessed unprocessed \
        [--sessions scene_to_session.json] [--conditions conditions.json] \
        [--blind-checkpoint <sha256>] --out reports/gate

Exit code: 0 pass, 1 fail, 2 usage or input error, 3 inconclusive.  While
configs/decision_rules.yaml has status 'proposed' the verdict is advisory
(printed in the report).

* A session is the scene id without its last ``_<index>`` part (``MTG_32000_004``
  → ``MTG_32000``, as in the blind verdicts) unless ``--sessions`` maps scenes to
  sessions.  Scene values are averaged per session; a session in which a system
  lacks a value for some scene is incomplete and cannot lead to a pass.
* ``--conditions`` maps every **session** to a condition; without it the
  per-condition regression rule is inconclusive.
* Rows written by a blind evaluation carry ``meta.frozen_sha256``.  They are
  judged only with ``--blind-checkpoint`` equal to that frozen hash.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from evaluation.gate import decide, load_rules, report_markdown  # noqa: E402

EXIT_PASS, EXIT_FAIL, EXIT_USAGE, EXIT_INCONCLUSIVE = 0, 1, 2, 3
METRICS = ("wer", "cpwer", "der")


def session_of_scene(scene_id: str) -> str:
    return scene_id.rsplit("_", 1)[0]


def sessions_from_comparison(rep: dict, roles: dict, scene_to_session: dict | None = None) -> dict:
    """session -> role -> metric (mean over the session's scenes).

    Every role must have a value for every scene of the session; otherwise the
    metric is NaN, which the gate treats as incomplete.
    """
    inv = {v: k for k, v in roles.items()}
    scenes: dict = {}                                    # session -> set of scenes (any system)
    values: dict = {}                                    # (session, role, metric) -> {scene: value}
    seen_metrics = set()
    for row in rep["rows"]:
        sid = row["scene_id"]
        ses = scene_to_session[sid] if scene_to_session is not None else session_of_scene(sid)
        scenes.setdefault(ses, set()).add(sid)
        role = inv.get(row["system"])
        if role is None:
            continue
        for k in METRICS:
            if row.get(k) is not None:
                seen_metrics.add(k)
                values.setdefault((ses, role, k), {})[sid] = float(row[k])
    out: dict = {}
    for ses, ids in scenes.items():
        out[ses] = {}
        for role in roles:
            out[ses][role] = {}
            for k in seen_metrics:
                got = values.get((ses, role, k), {})
                out[ses][role][k] = sum(got.values()) / len(ids) if set(got) == ids else float("nan")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--comparison", required=True)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--fixed-baseline", required=True)
    ap.add_argument("--unprocessed", default="unprocessed")
    ap.add_argument("--rules", default=str(ROOT / "configs" / "decision_rules.yaml"))
    ap.add_argument("--sessions", default=None, help="JSON {scene_id: session_id} (default: scene id without _<index>)")
    ap.add_argument("--conditions", default=None, help="JSON {session_id: condition}")
    ap.add_argument("--blind-checkpoint", default=None, help="sha256 of the frozen candidate (blind comparisons only)")
    ap.add_argument("--out", default=str(ROOT / "reports" / "gate"))
    a = ap.parse_args()

    def read(path):
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)

    rep = read(a.comparison)
    frozen = (rep.get("meta") or {}).get("frozen_sha256")
    if frozen != a.blind_checkpoint:
        ap.error("--blind-checkpoint must equal the frozen hash of a blind comparison "
                 f"(comparison: {frozen or 'not a blind run'}, given: {a.blind_checkpoint or 'nothing'})")
    roles = {"candidate": a.candidate, "fixed_baseline": a.fixed_baseline, "unprocessed": a.unprocessed}
    missing = sorted(set(roles.values()) - {r["system"] for r in rep["rows"]})
    if missing:
        ap.error(f"systems not in the comparison: {missing}")
    try:
        sessions = sessions_from_comparison(rep, roles, read(a.sessions) if a.sessions else None)
    except KeyError as exc:
        ap.error(f"--sessions has no entry for scene {exc}")
    cond = read(a.conditions) if a.conditions else None
    if cond is not None:
        unknown = sorted(set(cond) - set(sessions))
        if unknown:
            ap.error(f"--conditions keys are not sessions of this comparison: {unknown[:5]}")
    d = decide(load_rules(a.rules), sessions, "candidate", cond)
    d["systems"] = roles
    d["blind_checkpoint"] = a.blind_checkpoint
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "gate.json"), "w", encoding="utf-8") as fh:
        json.dump(d, fh, indent=1)
    md = report_markdown(d)
    with open(os.path.join(a.out, "gate.md"), "w", encoding="utf-8") as fh:
        fh.write(md)
    sys.stdout.buffer.write(md.encode("utf-8"))
    return {"pass": EXIT_PASS, "fail": EXIT_FAIL, "inconclusive": EXIT_INCONCLUSIVE}[d["verdict"]]


if __name__ == "__main__":
    sys.exit(main())
