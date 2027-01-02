"""Score points where they are simulated, and record them elsewhere.

A ramp trace is hundreds of megabytes of text, too much to copy back from the
fleet, so ``sim/tools/fleet_points.py`` runs :func:`save` on the instance and
only the scored JSON returns. ``harness.cli run --results DIR`` then builds the
ordinary record from it with :func:`load_results`. Each file carries the
simulator version and source commit. Deck, trace scorer and limit hashes
must match the bench being recorded, even across different commits.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from .batch import batch_deck_text
from .report import git_provenance
from .runner import PointResult, collect_point
from .strict_json import no_duplicate_keys


class FleetError(RuntimeError):
    """Returned results that do not belong to this bench."""


def deck_sha256(tb, pdk, point) -> str:
    """Hash of the host-independent deck (PDK root as a variable, fragment inline)."""
    return hashlib.sha256(batch_deck_text(tb, pdk, point, num_threads=1).encode()).hexdigest()


def source_commit() -> str:
    """git archive substitutes the full commit on workers without .git."""
    archive = "$Format:%H$"
    if not archive.startswith("$"):
        return archive
    commit = git_provenance(Path(__file__).resolve().parents[2])["commit"]
    if commit == "unknown":
        raise FleetError("cannot identify scoring commit, use a Git checkout or git archive")
    return commit


def scoring_sha256(tb) -> str:
    """Deck bytes alone don't capture trace measurements or their limits."""
    config = json.dumps([tb.soa, tb.measure, tb.checks], sort_keys=True)
    digest = hashlib.sha256(config.encode())
    for name in ("soa.py", "traces.py"):
        digest.update(Path(__file__).with_name(name).read_bytes())
    return digest.hexdigest()


def validate_source(tb, pdk, point, data, source):
    """Check either an imported point or a committed convergence row."""
    if data.get("deck_sha256") != deck_sha256(tb, pdk, point):
        raise FleetError(f"{source}: simulated from a different deck")
    if data.get("scoring_sha256") != scoring_sha256(tb):
        raise FleetError(f"{source}: different scoring code or limits")
    if not re.fullmatch(r"[0-9a-f]{40}", data.get("commit", "")):
        raise FleetError(f"{source}: missing source commit")


def save(directory: Path, tb, pdk, result: PointResult, ngspice: str, commit: str | None = None) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    log = result.log_path.read_text(errors="replace") if result.log_path else ""
    failure = result.message if result.status == "error" else ""
    exited = re.search(r"ngspice exit -?\d+", result.message)
    path = directory / f"{result.point.corner_id}.json"
    path.write_text(json.dumps({
        "corner_id": result.point.corner_id, "deck_sha256": deck_sha256(tb, pdk, result.point),
        "ngspice": ngspice, "seconds": result.seconds,
        "commit": commit or source_commit(), "scoring_sha256": scoring_sha256(tb),
        "failure": failure or (exited[0] if exited else ""), "output": log, "stress": result.soa,
    }) + "\n")
    return path


def simulator(directory: Path) -> str:
    """The one ngspice version that produced every returned point."""
    found = {json.loads(p.read_text())["ngspice"] for p in directory.glob("*.json")}
    if len(found) != 1:
        raise FleetError(f"{directory}: expected one simulator version, found {sorted(found)}")
    return found.pop()


def load_results(tb, pdk, points, directory: Path, log_dir: Path | None = None) -> list[PointResult]:
    results = []
    for point in points:
        path = directory / f"{point.corner_id}.json"
        if not path.is_file():
            raise FleetError(f"{directory}: no result for {point.corner_id}")
        data = json.loads(path.read_text(), object_pairs_hook=no_duplicate_keys)
        if data["corner_id"] != point.corner_id:
            raise FleetError(f"{path}: wrong point")
        validate_source(tb, pdk, point, data, path)
        refs = {"scoring": {k: data[k] for k in ("commit", "deck_sha256", "scoring_sha256", "ngspice")}}
        if log_dir is not None:
            deck, log = log_dir / f"{point.corner_id}.spice", log_dir / f"{point.corner_id}.log"
            deck.write_text(batch_deck_text(tb, pdk, point, num_threads=1))
            log.write_text(data["output"])
            refs.update(deck=deck.name, log=log.name, deck_path=deck, log_path=log)
        results.append(collect_point(tb, point, data["output"], data["stress"], data["seconds"],
                                     data["failure"], **refs))
    return results
