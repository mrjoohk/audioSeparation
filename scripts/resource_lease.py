"""PC-wide GPU / CPU-thread leases: runs the shared ai_skills command (skill ``resource-lease``) for this repository.

    python scripts/resource_lease.py status
    python scripts/resource_lease.py run --name d2-e3 --gpu --cpu 4 --expect 3h -- python scripts/run_d2_experiments.py --workers 4
    python scripts/resource_lease.py acquire --name bench --cpu 10 --expect 20m      # prints the lease id
    python scripts/resource_lease.py release <id>

Same as ``python <ai_skills>/skills/general/resource-lease/scripts/resource_lease.py``.  ``src/leases.py`` finds the
shared library (``AI_SKILLS_HOME``, else the workspace's ``ai_skills``) and fails when it is missing; the PC policy is
``resource_lease.toml`` at the workspace root.
"""
import runpy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import leases  # noqa: E402   (the shared module itself; see src/leases.py)

if __name__ == "__main__":
    runpy.run_path(str(Path(leases.__file__).with_name("resource_lease.py")), run_name="__main__")
