"""PC-wide resource leases: ``import leases`` gives the shared ai_skills module (skill ``resource-lease``), not a copy.

The code lives in ``<ai_skills>/skills/general/resource-lease/scripts/leases.py`` and the PC policy in
``resource_lease.toml`` at the workspace root; every project on this PC uses both, so two copies of the rules can
never decide on one lease file.  This file only loads that module under the name it was imported as and puts it in
``sys.modules`` in place of itself, so ``from leases import LeaseBook``, ``leases.main`` and
``monkeypatch.setattr(leases, ...)`` all act on the shared code.

The library is ``AI_SKILLS_HOME`` when that is set, else the nearest ``ai_skills`` above this repository (the
workspace's sibling checkout).  Without it the import fails; there is no private fallback.
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

SHARED = Path("skills", "general", "resource-lease", "scripts", "leases.py")


def shared_path() -> Path:
    """The shared ``leases.py``; ImportError naming every place looked at when it is not there."""
    home = os.environ.get("AI_SKILLS_HOME")
    if home:
        tried = [Path(home) / SHARED]
    else:
        tried = [folder / "ai_skills" / SHARED for folder in Path(__file__).resolve().parents[1].parents]
    for path in tried:
        if path.is_file():
            return path
    raise ImportError("공용 자원 예약 코드(ai_skills 스킬 resource-lease)를 찾지 못함: " + ", ".join(map(str, tried))
                      + ". AI_SKILLS_HOME을 ai_skills 저장소로 두거나 작업공간에 ai_skills를 둔다.")


_spec = importlib.util.spec_from_file_location(__name__, shared_path())
_shared = importlib.util.module_from_spec(_spec)
sys.modules[__name__] = _shared                 # the import statement hands out this module, not the shim
_spec.loader.exec_module(_shared)
