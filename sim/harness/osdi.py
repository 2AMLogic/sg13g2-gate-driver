"""Preflight: every OSDI model ``sim/pdk.json`` names exists, loads and
registers the model type expected of that file.

``python3 -m harness.osdi`` (from ``sim/``) runs the same check the ``run``
and ``selftest`` commands run before simulating. Run as a script it also
refuses a PDK that is not at the pinned revision; ``--pin-only`` checks only
that (``tools/build-osdi.sh`` does so before compiling).
"""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

from . import toolchain
from .pdk import Pdk, find_pdk
from .runner import batch_invocation

_LOAD_ERROR = re.compile(r"couldn't be loaded|error opening osdi|cannot open|failed to load",
                         re.IGNORECASE)
#: file name -> the model type (Verilog-A module, lower case) it must register.
EXPECTED_MODELS = {"psp103.osdi": "psp103va", "psp103_nqs.osdi": "pspnqs103va"}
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
    """Raise :class:`OsdiError` unless each required file loads and provides its
    model (:data:`EXPECTED_MODELS`). One ngspice launch per file, with only that
    file loaded (no user startup file), so the diagnostic names the bad one."""
    for path in pdk.osdi_files:
        if not path.is_file():
            raise OsdiError(f"required OSDI model missing: {path}\n{_HINT}")
        if any(ch.isspace() for ch in str(path)):
            raise OsdiError(f"OSDI path contains whitespace, pre_osdi cannot quote it: {path}")
        model = EXPECTED_MODELS.get(path.name)
        if model is None:
            raise OsdiError(f"no expected model is recorded for {path.name}; "
                            "add it to harness/osdi.py EXPECTED_MODELS")
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "check.cir").write_text(
                f"* OSDI load check\nV1 a 0 0\nN1 a a 0 0 probe\n.model probe {model}\n"
                f".control\npre_osdi {path}\n"
                "op\nprint v(a)\n.endc\n.end\n")
            argv, env = batch_invocation(ngspice, "check.cir")
            try:
                proc = subprocess.run(argv, env=env, cwd=tmp, check=False,
                                      capture_output=True, text=True, timeout=60)
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise OsdiError(f"could not run ngspice to load {path}: {exc}") from exc
        output = proc.stdout + proc.stderr
        if proc.returncode or _LOAD_ERROR.search(output) or "v(a) =" not in output:
            raise OsdiError(f"required OSDI model does not load: {path} must provide "
                            f"model type {model!r}\n"
                            f"{_diagnostic(output)}\n{_HINT}")


def check_pin(pdk: Pdk) -> None:
    """Raise :class:`OsdiError` unless the PDK is at the pinned revision."""
    pinned = toolchain.load_pins().get("pdk_version")
    if pinned and pdk.version != pinned:
        raise OsdiError(f"PDK at {pdk.path} is revision {pdk.version!r}, but "
                        f"sim/toolchain.json pins {pinned!r}")


def main(argv: list[str]) -> int:
    if argv not in ([], ["--pin-only"]):
        print("usage: python3 -m harness.osdi [--pin-only]", file=sys.stderr)
        return 2
    try:
        found = find_pdk()
        check_pin(found)
        if not argv:
            check(found)
    except Exception as exc:  # noqa: BLE001 - a CLI: print, exit 1
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if not argv:
        print(f"OK: {len(found.osdi_files)} OSDI models load from {found.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
