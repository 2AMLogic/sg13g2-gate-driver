"""Preflight: every OSDI model ``sim/pdk.json`` names exists and loads.

``python3 -m harness.osdi`` (from ``sim/``) runs the same check the ``run``
and ``selftest`` commands run before simulating.
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

from .pdk import Pdk, find_pdk

_LOAD_ERROR = re.compile(r"couldn't be loaded|error opening osdi|cannot open|failed to load",
                         re.IGNORECASE)
_HINT = ("Build them from the pinned PDK sources with sim/tools/build-osdi.sh "
         "(see sim/README.md).")


class OsdiError(RuntimeError):
    pass


def _diagnostic(output: str) -> str:
    """The lines saying what went wrong, else the end of the output."""
    errors = [line.strip() for line in output.splitlines()
              if _LOAD_ERROR.search(line) or line.lstrip().lower().startswith("error")]
    return "\n".join(errors[:6]) or output.strip()[-600:]


def check(pdk: Pdk, ngspice: str = "ngspice") -> None:
    """Raise :class:`OsdiError` unless each required model loads. One ngspice
    launch per model, so the diagnostic names the bad one."""
    for path in pdk.osdi_files:
        if not path.is_file():
            raise OsdiError(f"required OSDI model missing: {path}\n{_HINT}")
        if any(ch.isspace() for ch in str(path)):
            raise OsdiError(f"OSDI path contains whitespace, pre_osdi cannot quote it: {path}")
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "check.cir").write_text(
                f"* OSDI load check\nV1 a 0 1\nR1 a 0 1k\n.control\npre_osdi {path}\n"
                "op\nprint v(a)\n.endc\n.end\n")
            try:
                proc = subprocess.run([ngspice, "-b", "check.cir"], cwd=tmp, check=False,
                                      capture_output=True, text=True, timeout=60)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise OsdiError(f"could not run ngspice to load {path}: {exc}") from exc
        output = proc.stdout + proc.stderr
        if proc.returncode or _LOAD_ERROR.search(output) or "v(a) =" not in output:
            raise OsdiError(f"required OSDI model does not load: {path}\n"
                            f"{_diagnostic(output)}\n{_HINT}")


if __name__ == "__main__":
    try:
        found = find_pdk()
        check(found)
    except Exception as exc:  # noqa: BLE001 - a CLI: print, exit 1
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1) from None
    print(f"OK: {len(found.osdi_files)} OSDI models load from {found.path}")
