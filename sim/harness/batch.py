"""Deck-list transport: run a composed PVT grid off-host through ``klt sim``.

BLOCK LAYER on the generic core. :func:`run_grid_batch` composes the same
deck :func:`runner.compose_deck` writes for a local run, ships the grid as
one ``klt sim`` *deck-list request* (``decks[]``, ``models.pdk`` = the
variant) and turns what comes back into :class:`runner.PointResult` objects
shaped exactly like local ones, so records do not depend on where the
points ran. ``klt sim`` is the documented entry point for off-host
capacity (``klt sim`` docs, "Driving ``klt sim`` from a block harness" and
"Pre-composed decks"); nothing here launches ``ngspice`` itself.

Deck bytes: the PDK is named through ``$PDK_ROOT/<variant>/...`` so the
runner resolves its own install (an absolute path under the submitting
host's ``$PDK_ROOT`` is refused by ``klt``), and the frozen testbench
fragment is spliced into the deck in place of its ``.include`` (the frozen
copy still travels beside the deck as a declared input). Every unit's raw
stdout/stderr is kept as the point's ``.log`` and the deck as its
``.spice``; a stress deck's ``.wave`` output is copied into the evidence
bundle and scored locally by :func:`soa.score`.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from pathlib import Path

from . import soa
from .corners import check_unique_artifact_ids
from .runner import PointResult, compose_deck, parse_measurements, _ERROR_RE

KLT = "klt"
DEFAULT_CAPACITY_WAIT_S = 600
#: Exit codes of ``klt sim`` that carry a JSON report on stdout.
REPORT_EXIT_CODES = (0, 3, 4)


class BatchError(RuntimeError):
    """``klt sim`` produced no report; ``stderr`` is its transcript."""


def batch_deck_text(tb, pdk, point, num_threads: int = 0) -> str:
    """``compose_deck`` output re-spelled for the runner: PDK files through
    ``$PDK_ROOT/<variant>``, the frozen fragment as a sibling file."""
    text = compose_deck(tb, pdk, point, num_threads=num_threads)
    root = str(pdk.path)
    if "$PDK_ROOT" in text or root not in text:
        raise BatchError("deck does not name the submitting host's PDK root")
    text = text.replace(root, f"$PDK_ROOT/{pdk.variant}")
    include = str(tb.include_path)
    if f'"{include}"' not in text:
        raise BatchError("deck does not include the frozen fragment by absolute path")
    # klt ships deck bytes verbatim and stages only the deck's own directory, so the
    # frozen fragment is spliced in (it is still frozen beside the deck in the bundle).
    fragment = tb.captured_netlist().decode("utf-8").rstrip("\n")
    text = text.replace(f'.include "{include}"', fragment)
    return text


def write_request(tb, pdk, points, request_dir: Path, workdir: Path, num_threads: int = 0) -> Path:
    """Compose every deck under ``request_dir/decks`` and write the request."""
    check_unique_artifact_ids(points)
    decks_dir = request_dir / "decks"
    decks_dir.mkdir(parents=True, exist_ok=True)
    entries = []
    for point in points:
        deck = decks_dir / f"{point.corner_id}.spice"
        deck.write_text(batch_deck_text(tb, pdk, point, num_threads=num_threads))
        outputs = [f"{point.corner_id}.wave"] if tb.soa is not None else []
        entries.append({
            "id": point.corner_id,
            "deck": f"decks/{point.corner_id}.spice",
            "inputs": [{"path": str(tb.include_path), "name": tb.netlist.name}],
            "outputs": outputs,
            "timeout_s": 1800,
        })
    request = {
        "backend": "batch",
        "models": {"pdk": pdk.variant},
        "decks": entries,
        "options": {"timeout_s": 1800},
        "batch": {"capacity_wait_s": DEFAULT_CAPACITY_WAIT_S},
    }
    path = request_dir / "request.json"
    path.write_text(json.dumps(request, indent=2) + "\n")
    return path


def run_klt_sim(request_path: Path, outdir: Path, report_path: Path, backend: str = "batch",
                klt: str = KLT, timeout_s: int | None = None) -> dict:
    """Submit one request and return its report dict (any status). Raises
    :class:`BatchError` when ``klt`` exits without a report."""
    argv = [klt, "sim", str(request_path), "--backend", backend, "--format", "json",
            "-o", str(outdir), "--report-out", str(report_path)]
    if backend == "batch":
        argv += ["--wait-for-capacity", str(DEFAULT_CAPACITY_WAIT_S)]
    proc = subprocess.run(argv, capture_output=True, text=True, check=False, timeout=timeout_s)
    transcript = request_path.parent / "klt-transcript.log"
    transcript.write_text(proc.stdout + "\n--- stderr ---\n" + proc.stderr)
    if proc.returncode in REPORT_EXIT_CODES and proc.stdout.strip():
        return json.loads(proc.stdout)
    envelope = None
    start = proc.stderr.find("{")
    if start >= 0:
        try:
            envelope = json.JSONDecoder().raw_decode(proc.stderr[start:])[0]
        except ValueError:
            envelope = None
    code = (envelope or {}).get("error", {}).get("code", "")
    raise BatchError(f"klt sim exited {proc.returncode} without a report ({code}); see {transcript}")


def _unit_files(outdir: Path, unit_id: str) -> dict[str, Path]:
    base = outdir / unit_id
    return {
        "dir": base,
        "stdout": base / "stdout.bin",
        "stderr": base / "stderr.bin",
        "wave": base / f"{unit_id}.wave",
    }


def collect(tb, pdk, points, report: dict, outdir: Path, workdir: Path, log_dir: Path | None,
            seconds_by_id: dict[str, float] | None = None) -> list[PointResult]:
    """Turn a collected ``klt sim`` deck-list report into point results."""
    units = {u.get("id"): u for u in report.get("units", report.get("decks", []))}
    results = []
    for point in points:
        unit = units.get(point.corner_id, {})
        files = _unit_files(outdir, point.corner_id)
        status_text = str(unit.get("status", "missing"))
        output = ""
        for key in ("stdout", "stderr"):
            path = files[key]
            if path.is_file():
                output += path.read_text(errors="replace") + "\n"
        if not output and status_text != "missing":
            output = json.dumps(unit, indent=2) + "\n"
        deck_name = f"{point.corner_id}.spice"
        log_name = f"{point.corner_id}.log"
        if log_dir is not None:
            log_dir.mkdir(parents=True, exist_ok=True)
            (log_dir / log_name).write_text(output or f"klt sim unit status: {status_text}\n")
            src = request_deck(workdir, point)
            if src.is_file():
                shutil.copyfile(src, log_dir / deck_name)
        measurements = parse_measurements(output)
        missing = [name for name in tb.measure if name not in measurements]
        first_error = next((line.strip() for line in output.splitlines() if _ERROR_RE.match(line)), "")
        stress = None
        if tb.soa is not None:
            if files["wave"].is_file():
                plan = soa.plan(tb.captured_netlist().decode("utf-8"), tb.analyses, tb.soa, tb.options,
                                tb.measure.values())
                stress = soa.score(plan, files["wave"], soa.reported_rows(output))
                if log_dir is not None:
                    shutil.copyfile(files["wave"], log_dir / files["wave"].name)
            else:
                stress = {"verdict": "ERROR", "reason": f"klt sim returned no waveform (unit status {status_text})",
                          "results": []}
        if status_text not in ("pass", "ok") and not measurements:
            point_status, message = "error", f"klt sim unit status {status_text}: {unit.get('error', unit.get('message', ''))}".strip()
        elif missing or first_error:
            point_status = "failed"
            message = first_error or f"measurements missing: {', '.join(missing)}"
        elif stress is not None and stress["verdict"] != "PASS":
            point_status, message = "failed", soa.failure_message(stress)
        else:
            point_status, message = "ok", ""
        results.append(PointResult(
            point=point, status=point_status, measurements=measurements, missing=missing,
            seconds=round((seconds_by_id or {}).get(point.corner_id, 0.0), 3),
            deck=deck_name if log_dir is not None else "", log=log_name if log_dir is not None else "",
            message=message, soa=stress,
        ))
    return results


def request_deck(workdir: Path, point) -> Path:
    return workdir / "decks" / f"{point.corner_id}.spice"


def run_grid_batch(tb, pdk, points, workdir: Path, request_dir: Path, log_dir: Path | None = None,
                   backend: str = "batch", timeout_s: int | None = None) -> tuple[list[PointResult], dict]:
    """Compose, submit, collect. Returns the results in grid order and the report."""
    request_path = write_request(tb, pdk, points, request_dir, workdir)
    outdir = request_dir / "out"
    report_path = request_dir / "report.json"
    started = time.monotonic()
    report = run_klt_sim(request_path, outdir, report_path, backend=backend, timeout_s=timeout_s)
    elapsed = time.monotonic() - started
    seconds = {p.corner_id: elapsed for p in points}
    results = collect(tb, pdk, points, report, outdir, request_dir, log_dir, seconds)
    return results, report
