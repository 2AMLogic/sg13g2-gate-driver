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
import math
import re
from pathlib import Path

from . import soa
from .batch import batch_deck_text
from .report import git_provenance
from .runner import PointResult, collect_point
from .strict_json import no_duplicate_keys


class FleetError(RuntimeError):
    """Returned results that do not belong to this bench."""


def deck_sha256(tb, pdk, point, num_threads=1) -> str:
    """Hash of the host-independent deck (PDK root as a variable, fragment inline)."""
    return hashlib.sha256(batch_deck_text(tb, pdk, point, num_threads=num_threads).encode()).hexdigest()


def source_commit(git=None) -> str:
    """git archive substitutes the full commit on workers without .git."""
    archive = "$Format:%H$"
    if not archive.startswith("$"):
        return archive
    if git is not None:
        return git["commit"]  # local run, captured before simulation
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


#: Results scored before UVL.10 was timed from the exact falling threshold.
#: That change edited only ``traces.undervoltage`` and ``traces.sequence``, which
#: no profile below uses, so these hashes stand for the same scoring. Each maps
#: to the one current hash it equals. Any later change to the scorer or to a
#: bench's limits changes that hash and retires the entry.
SAME_SCORING = {
    # switching: sw_*_l0, then the inductive benches
    "7c49cdc5ebdface4501ce93379295a745523c5b1ab9c1ba9e1d4536222b54440":
        "65e733d6849393d798be8afd0d45b4f739d82c93ba277ec58edabfc4c9ea970d",
    "5c5ec75d9fd83cafe1b9f303ffef93b94ae1462bae230374c2b2a2a8b1fd60d7":
        "fd9cd878e9478270defd2010b37b231ef5bb3b9cbf0cb1999dd9b4c61e604229",
    # absent: seq_vddh_absent_toggle, seq_vddl_absent_hi, seq_vddl_absent_toggle
    "18d3a5652801d4cff96e25053cc2878b2eef465f5c514b36d602a29b5e8c870c":
        "2d71ef74e9dd475fefdaed86100dcca5423c2b00cf8050a3d2c5758e1beb5617",
    "9cd68dab2ddf10a8f60ebe09ba77d09334867f1bc0997d6349c1a442bae24744":
        "7a7384e72af191c7d4d8830f3ab3e9ddce3bfb3122654e300e5604956983fbcc",
    "bcceb0217b2457961d95cf7622fc504bcde4b64276f0cb69ca57fcfe3f9b152d":
        "8ab727effc55dc77d2cfd63991eb7f4edb39b634f894ed821042c817f98c75de",
    # hold_5ma, then step_*
    "4794ed662c39a14a99e159009b318cb868cddb10bbb911d2a2574a882dc39506":
        "9dc5c2f2e9b76c91f5a69fe4be4eae4e0068b01e585104f24729b948ba5b2039",
    "28925769009cb5899ae5a57e94f3bd6a3007c86d8b3d5c0ba9c555f620b6f987":
        "f42a98def3aebf527bbaf993567779895a4683a9a96d7841687313da23409b0e",
    # ramp: uvh_*, then uvl_*
    "6ad6201fbd39efc92a328e615cc6ee5af2092206c78cf03b77a0fc8cd65f93bf":
        "d41d39e38003bb73f0e3faabf016e267ec844071570d49accf0e02f78cd7dc83",
    "3dea2b7c4753f3d894847fae7ad6327ab11777acd74037c4c5c04d20d15a6113":
        "a17da65e3f017ee6775166dbec5ae338fed6c570366a118fadfd58bbbbfce8c9",
}


def scoring_source(tb, pdk, point, ngspice, commit, num_threads=1):
    """Identify the same inputs for local records and returned fleet points."""
    return {"commit": commit, "ngspice": ngspice, "scoring_sha256": scoring_sha256(tb),
            "deck_sha256": deck_sha256(tb, pdk, point, num_threads)}


def validate_source(tb, pdk, point, data, source):
    """Check either an imported point or a committed convergence row."""
    if data.get("deck_sha256") != deck_sha256(tb, pdk, point):
        raise FleetError(f"{source}: simulated from a different deck")
    scored = data.get("scoring_sha256")
    if SAME_SCORING.get(scored, scored) != scoring_sha256(tb):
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
        "corner_id": result.point.corner_id, "seconds": result.seconds,
        **scoring_source(tb, pdk, result.point, ngspice, commit or source_commit()),
        "failure": failure or (exited[0] if exited else ""), "output": log, "stress": result.soa,
    }) + "\n")
    return path


def simulator(directory: Path) -> str:
    """The one ngspice version that produced every returned point."""
    found = {json.loads(p.read_text())["ngspice"] for p in directory.glob("*.json")}
    if len(found) != 1:
        raise FleetError(f"{directory}: expected one simulator version, found {sorted(found)}")
    return found.pop()


def _finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def _profile_limit(row, model, pair, temp_c, bound, source):
    """Check the bias classification independently of the returned grade."""
    signed = row.get("signed_v")
    if not _finite(signed) or abs(signed) != row["peak_v"]:
        raise FleetError(f"{source}: inconsistent signed peak")
    oriented = signed if model.endswith("nmos") else -signed
    if pair == "vgs":
        published = 27 if "_hv_" in model else 125
        normal = "SOA.1" if temp_c == published else "SOA.2"
        allowed = ("SOA.9",) if oriented < 0 else (normal,)
    elif pair in ("vbs", "vbd"):
        allowed = ("SOA.7",) if oriented > 0 else ("SOA.6",)
    elif pair == "vds":
        # The gate/body samples at the drain peak are not in the compact
        # result. Both bias classes use the manifest's VDS bound.
        allowed = ("SOA.4", "SOA.5")
    else:
        allowed = ("SOA.3",)
    if row.get("row") not in allowed:
        raise FleetError(f"{source}: inconsistent stress bias for {model} {pair}")
    warning = 1.6 if "_lv_" in model or pair in ("vbs", "vbd") else 3.0
    if (row.get("model_limit_v") != warning
            or row.get("model_flag") is not (abs(signed) > warning + soa._ROUNDOFF_V)):
        raise FleetError(f"{source}: inconsistent model warning")
    return (0.30 if row["row"] == "SOA.7" else bound["max_v"],
            "ratified" if row["row"] == "SOA.1" else "proposed")


def validate_stress(tb, point, data, source):
    """Reject a partial or self-contradictory stress table before scoring."""
    stress = data.get("stress")
    if tb.soa is None:
        if stress is not None:
            raise FleetError(f"{source}: unexpected stress report")
        return
    if not isinstance(stress, dict) or not isinstance(stress.get("results"), list):
        raise FleetError(f"{source}: missing stress report")
    verdict = stress.get("verdict")
    if (verdict == "ERROR" and isinstance(stress.get("reason"), str) and stress["reason"]
            and not stress["results"] and "measurements" not in stress):
        return  # A failed simulation stays unevaluable in collect_point.
    if verdict not in ("PASS", "FAIL") or not stress["results"]:
        raise FleetError(f"{source}: invalid stress verdict or empty results")
    plan = soa.plan(tb.captured_netlist().decode(), tb.analyses, tb.soa, tb.options)
    measurements = stress.get("measurements", {})
    if (not isinstance(measurements, dict) or not all(_finite(v) for v in measurements.values())
            or any(tb.measure.get(k) != "@trace" for k in measurements)):
        raise FleetError(f"{source}: invalid stress trace measurements")
    samples = stress.get("samples")
    if (type(samples) is not int or samples < 2 or samples != soa.reported_rows(data["output"])
            or stress.get("stop_time_s") != plan.stop_time_s):
        raise FleetError(f"{source}: inconsistent stress trace length")
    expected = {(d.name, p): d.model for d in plan.devices for p in soa.PAIRS}
    seen = set()
    failed = False
    for row in stress["results"]:
        if not isinstance(row, dict) or not all(isinstance(row.get(k), str) for k in ("device", "pair")):
            raise FleetError(f"{source}: malformed stress row")
        key = row["device"], row["pair"]
        model = expected.get(key)
        if model is None or row.get("model") != model:
            raise FleetError(f"{source}: unexpected device, model or pair {key}")
        peak, at = row.get("peak_v"), row.get("t_peak_s")
        if not _finite(peak) or peak < 0 or not _finite(at) or not 0 <= at <= plan.stop_time_s * (1 + 1e-6):
            raise FleetError(f"{source}: invalid stress peak at {key}")
        bound = plan.bounds.get(model, {}).get(row["pair"])
        if plan.profile:
            limit, basis = _profile_limit(row, model, row["pair"], point.temp_c, bound, source)
        else:
            limit, basis = bound and bound["max_v"], bound and bound["basis"]
        identity = (*key, row["row"] if plan.profile else None)
        if identity in seen:
            raise FleetError(f"{source}: duplicate stress row {identity}")
        seen.add(identity)
        status = "UNCHECKED" if limit is None else "FAIL" if peak > limit + soa._ROUNDOFF_V else "PASS"
        if row.get("max_v") != limit or row.get("basis") != basis or row.get("status") != status:
            raise FleetError(f"{source}: inconsistent stress limit or status at {identity}")
        failed |= status == "FAIL"
    if {key[:2] for key in seen} != expected.keys() or verdict != ("FAIL" if failed else "PASS"):
        raise FleetError(f"{source}: incomplete coverage or inconsistent stress verdict")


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
        validate_stress(tb, point, data, path)
        refs = {"scoring": {k: data[k] for k in ("commit", "deck_sha256", "scoring_sha256", "ngspice")}}
        if log_dir is not None:
            deck, log = log_dir / f"{point.corner_id}.spice", log_dir / f"{point.corner_id}.log"
            deck.write_text(batch_deck_text(tb, pdk, point, num_threads=1))
            log.write_text(data["output"])
            refs.update(deck=deck.name, log=log.name, deck_path=deck, log_path=log)
        results.append(collect_point(tb, point, data["output"], data["stress"], data["seconds"],
                                     data["failure"], **refs))
    return results
