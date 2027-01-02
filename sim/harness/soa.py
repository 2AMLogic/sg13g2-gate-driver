"""Instantaneous terminal-pair stress check for SG13G2 MOS devices.

BLOCK LAYER on the generic core. A ``tb.json`` with an ``soa`` block has every
MOS device of its netlist fragment monitored on all six terminal pairs over
every transient sample (at full precision):

    "soa": {"bounds": {"sg13_hv_nmos": {"vgs": {"max_v": 3.3, "basis": "..."}}}}

:func:`plan` reads the devices out of the fragment, :func:`export_lines` makes
ngspice write their node voltages, and :func:`score` checks the samples. A pair
with no configured bound is reported ``UNCHECKED`` with its peak. Anything that
would leave an enabled check without trustworthy data is an error, never a
pass. The devices are read statically and one transient is scored, so only
what keeps both true is accepted: :data:`ALLOWED_CARDS` dot cards (no
``.if``, ``.subckt`` or analysis cards), :data:`ALLOWED_COMMANDS` analyses (no
loops or ``run``), no raw semiconductor cards and no device net named ``gnd``
(whether that is ground depends on simulator settings; write ``0``). Also
refused or failed: a
bound naming a model the deck does not use, ``interp`` (which replaces the
solver's samples), or a missing, malformed, non-finite, truncated or thinned
waveform (its rows must match the row count ngspice reports for the transient).

Peaks are taken over the solver's own timesteps; an excursion between two of
them is not seen. This table of bounds ratifies nothing (issue #1 does).
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from pathlib import Path

from . import traces
from .testbench import _logical_lines

MODELS = ("sg13_hv_nmos", "sg13_hv_pmos", "sg13_lv_nmos", "sg13_lv_pmos")

#: pair -> indices into a device's (drain, gate, source, body) nets.
PAIRS = {
    "vgs": (1, 2), "vgd": (1, 0), "vgb": (1, 3),
    "vds": (0, 2), "vbs": (3, 2), "vbd": (3, 0),
}

#: Fragment dot cards (as prefixes) that neither add, remove nor re-simulate
#: a circuit.
ALLOWED_CARDS = (".param", ".csparam", ".model", ".option", ".ic", ".nodeset",
                 ".func", ".global")
#: Analysis commands that cannot run the one ``tran`` a second time.
ALLOWED_COMMANDS = ("tran", "op", "dc", "ac", "noise", "meas", "measure", "let",
                    "print", "alter", "altermod", "set", "unset", "echo")
_GROUND = "0"
#: Excess over a bound that is solver round-off, not stress: a source set to
#: exactly the bound may solve to one unit in the last place above it.
_ROUNDOFF_V = 1e-9
_SUFFIXES = {"": 1.0, "meg": 1e6, "k": 1e3, "m": 1e-3, "u": 1e-6,
             "n": 1e-9, "p": 1e-12, "f": 1e-15}
_INTERP = re.compile(r"\binterp\b", re.IGNORECASE)
_ROWS = re.compile(r"^length\(time\) = ([0-9.]+(?:e[+-]?\d+)?)\s*$", re.MULTILINE)
_TIME = re.compile(r"((?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?)(meg|[kmunpf])?s?")


class SoaError(ValueError):
    """A stress check that cannot be set up or trusted."""


@dataclass(frozen=True)
class Device:
    name: str
    model: str
    nets: tuple[str, str, str, str]  # drain, gate, source, body


#: Trace profiles and the vectors each saves beyond the device nodes.
PROFILES = {
    "switching": ("i(vcl)", "i(vsn)", "i(vsp)"), "vddh": (), "vddl": (),
    "sequence": ("v(vhr)", "v(vhf)", "v(vlr)", "v(vlf)"),
    "absent": ("i(vin)", "i(vls)", "i(vhs)"),
    "step": ("v(thr)",), "hold": (),
}


@dataclass(frozen=True)
class Plan:
    devices: tuple[Device, ...]
    bounds: dict  # model -> pair -> {"max_v": float, "basis": str}
    stop_time_s: float
    profile: str = ""

    @property
    def currents(self) -> list[str]:
        return list(PROFILES.get(self.profile, ()))

    @property
    def nodes(self) -> list[str]:
        """Non-ground nets to save, in a stable order."""
        return sorted({n for d in self.devices for n in d.nets if n != _GROUND})


def validate_config(config: object) -> dict:
    """Check the shape of a manifest's ``soa`` block; return its bounds."""
    if not isinstance(config, dict) or set(config) - {"bounds", "profile"} or "bounds" not in config:
        raise SoaError("'soa' must be an object holding 'bounds'")
    if config.get("profile", "") not in ("", *PROFILES):
        raise SoaError("unknown trace profile")
    bounds = config["bounds"]
    if not isinstance(bounds, dict) or not bounds:
        raise SoaError("'soa.bounds' must be a non-empty object")
    for model, pairs in bounds.items():
        if model not in MODELS:
            raise SoaError(f"'soa.bounds': unknown model {model!r} (known: {', '.join(MODELS)})")
        if not isinstance(pairs, dict) or not pairs:
            raise SoaError(f"'soa.bounds.{model}' must be a non-empty object")
        for pair, bound in pairs.items():
            where = f"'soa.bounds.{model}.{pair}'"
            if pair not in PAIRS:
                raise SoaError(f"{where}: unknown terminal pair (known: {', '.join(PAIRS)})")
            if not isinstance(bound, dict) or set(bound) != {"max_v", "basis"}:
                raise SoaError(f"{where} must hold exactly 'max_v' and 'basis'")
            volts = bound["max_v"]
            if (isinstance(volts, bool) or not isinstance(volts, (int, float))
                    or not math.isfinite(volts) or volts <= 0):
                raise SoaError(f"{where}: max_v must be a positive finite number, got {volts!r}")
            if not isinstance(bound["basis"], str) or not bound["basis"].strip():
                raise SoaError(f"{where}: basis must be a non-blank string")
    return bounds


def devices_in(netlist_text: str) -> tuple[Device, ...]:
    """Every MOS instance of a flat netlist fragment."""
    devices: list[Device] = []
    for _, card in _logical_lines(netlist_text):
        tokens = re.sub(r"\s*=\s*", "=", card).lower().split()
        if not tokens:
            continue
        first = tokens[0]
        if first.startswith("."):
            if not first.startswith(ALLOWED_CARDS):
                raise SoaError(f"the stress check reads static flat fragments only: "
                               f"{first.split('(')[0]!r} could hide devices from it or "
                               "run an unchecked analysis")
        elif first[0] in "mnqdjz":
            raise SoaError(f"the stress check cannot monitor the raw semiconductor card {first!r}")
        elif first[0] == "x":
            words = []
            for token in tokens[1:]:
                if "=" in token:
                    break
                words.append(token)
            if len(words) != 5 or words[-1] not in MODELS:
                raise SoaError(f"the stress check cannot monitor instance {first!r}: expected "
                               f"four nets and one of {', '.join(MODELS)}")
            if "gnd" in words[:4]:
                raise SoaError(f"instance {first!r}: write ground as 0, not 'gnd' (the "
                               "stress check cannot tell which the simulator will use)")
            devices.append(Device(first, words[-1], tuple(words[:4])))
    return tuple(devices)


def _commands(analyses) -> list[list[str]]:
    split = (c.split() for a in analyses for c in re.split(r"[;\n]", a.lower()))
    return [c for c in split if c]


def stop_time(analyses) -> float:
    """The planned stop time of the one ``tran`` command among ``analyses``."""
    commands = _commands(analyses)
    for command in commands:
        if command[0] not in ALLOWED_COMMANDS:
            raise SoaError(f"the stress check scores one transient and cannot allow "
                           f"{command[0]!r} (allowed: {', '.join(ALLOWED_COMMANDS)})")
    trans = [c for c in commands if c[0] == "tran"]
    if len(trans) != 1:
        raise SoaError(f"the stress check needs exactly one 'tran' analysis, found {len(trans)}")
    values = [_TIME.fullmatch(word) for word in trans[0][1:] if word != "uic"]
    if len(values) < 2 or not all(values):
        raise SoaError(f"cannot read the times of {' '.join(trans[0])!r}")
    seconds = [float(m[1]) * _SUFFIXES[m[2] or ""] for m in values]
    if len(seconds) > 2 and seconds[2] != 0:
        raise SoaError("the stress check needs the whole transient: tstart must be 0")
    if seconds[1] <= 0:
        raise SoaError("tran stop time must be positive")
    return seconds[1]


def refuse_interp(netlist_text: str, analyses, options) -> None:
    """``interp`` resamples a transient onto the print step, hiding any pulse
    between two print points from the check."""
    cards = [c for _, c in _logical_lines(netlist_text) if c.lstrip().startswith(".")]
    for text in (*cards, *analyses, *options):
        if _INTERP.search(text):
            raise SoaError(f"the stress check needs the solver's own samples: remove "
                           f"'interp' from {text.strip()!r}")


def plan(netlist_text: str, analyses, config: object, options=(),
         measures=()) -> Plan:
    for expr in measures:  # these run after the export
        if re.search(r"[;\n]", expr):
            raise SoaError(f"the stress check cannot allow a command in measure {expr!r}")
    refuse_interp(netlist_text, analyses, options)
    bounds = validate_config(config)
    devices = devices_in(netlist_text)
    if config.get("profile"):
        for d in devices:
            if set(bounds.get(d.model, {})) != set(PAIRS):
                raise SoaError(f"{d.model} needs bounds on all pairs for a gate-driver profile")
        required = {"vddh", "vddl", "out"}
        if config["profile"] == "switching":
            required.update(("in", "vss", "pg", "vhp", "ngf", "vsn"))
        if not required.issubset({node for d in devices for node in d.nets}):
            raise SoaError("missing gate-driver profile nodes")
    unused = sorted(set(bounds) - {d.model for d in devices})
    if unused:
        raise SoaError(f"'soa.bounds' enables checks for {', '.join(unused)} but the "
                       "fragment has no such device")
    return Plan(devices, bounds, stop_time(analyses), config.get("profile", ""))


def export_lines(filename: str, plan_: Plan) -> list[str]:
    """Control-block lines writing time and node voltages to ``filename`` (a
    bare name in ngspice's cwd; ``wrdata`` cannot quote a path) and printing
    the transient's row count. The current plot is restored, so measurements
    still read the analysis they would read without the stress check.
    ``numdgt`` sets the precision ``wrdata`` writes: 17 digits round-trip a
    double, whatever the testbench set it to."""
    vectors = " ".join(["time", *(f"v({node})" for node in plan_.nodes)])
    if plan_.currents:
        vectors += " " + " ".join(plan_.currents)
    return ["  set soa_return = $curplot", "  setplot tran1", "  set numdgt=17",
            "  print length(time)", f"  wrdata {filename} {vectors}",
            "  set numdgt=10", "  setplot $soa_return"]


def reported_rows(output: str) -> int | None:
    """The transient's row count as ngspice printed it, or ``None`` unless it
    was printed exactly once."""
    found = _ROWS.findall(output)
    return int(float(found[0])) if len(found) == 1 else None


def read_waveforms(path: Path, nodes: list[str]) -> tuple[list[float], dict[str, list[float]]]:
    """Parse a ``wrdata`` file: a ``(scale, value)`` column pair per vector,
    ``time`` first."""
    try:
        rows = [[float(t) for t in line.split()]
                for line in path.read_text().splitlines() if line.strip()]
    except (OSError, ValueError) as exc:
        raise SoaError(f"waveform {path.name} missing or unreadable: {exc}") from exc
    width = 2 * (len(nodes) + 1)
    if not rows or any(len(row) != width for row in rows):
        raise SoaError(f"waveform {path.name}: expected rows of {width} columns")
    if not all(math.isfinite(v) for row in rows for v in row):
        raise SoaError(f"waveform {path.name}: non-finite sample")
    if any(len({row[1], *row[0::2]}) != 1 for row in rows):
        raise SoaError(f"waveform {path.name}: scale columns disagree with time")
    time = [row[0] for row in rows]
    return time, {node: [row[2 * i + 3] for row in rows] for i, node in enumerate(nodes)}


def _profile_waveforms(path, nodes):
    """Vectorized import for multi-million-value P45 traces."""
    import numpy as np

    try:
        data = np.loadtxt(path, comments=None, ndmin=2)
    except (OSError, ValueError) as exc:
        raise SoaError(f"waveform {path.name} missing or unreadable: {exc}") from exc
    width = 2 * (len(nodes) + 1)
    if not len(data) or data.shape[1] != width:
        raise SoaError(f"waveform {path.name}: expected rows of {width} columns")
    if not np.isfinite(data).all():
        raise SoaError(f"waveform {path.name}: non-finite sample")
    if not (data[:, ::2] == data[:, 1:2]).all():
        raise SoaError(f"waveform {path.name}: scale columns disagree with time")
    return data[:, 1].tolist(), {n: data[:, 2*i + 3].copy() for i, n in enumerate(nodes)}


def _peaks(device, voltages, time, temp_c):
    """One signed extremum per observed bias class (target-spec section 5)."""
    import numpy as np

    sign = 1 if device.model.endswith("nmos") else -1
    published = 27 if "_hv_" in device.model else 125
    d, g, s, b = (voltages[n] for n in device.nets)
    usual = sign * (g - s) >= 0
    zero_bias = (abs(g - s) <= 0.01) & (abs(b - s) <= 0.01)
    # VBS/VBD here are body minus diffusion, opposite of VSB/VDB.
    for pair, diff, mask, yes, no in (
        ("vgs", g - s, usual, "SOA.1" if temp_c == published else "SOA.2", "SOA.9"),
        ("vgd", g - d, None, "SOA.3", None),
        ("vgb", g - b, None, "SOA.3", None),
        ("vds", d - s, zero_bias, "SOA.4", "SOA.5"),
        ("vbs", b - s, sign * (b - s) > 0, "SOA.7", "SOA.6"),
        ("vbd", b - d, sign * (b - d) > 0, "SOA.7", "SOA.6"),
    ):
        if mask is None:
            k = abs(diff).argmax()
            yield pair, yes, float(diff[k]), time[k]
        else:
            for row, active in ((yes, mask), (no, ~mask)):
                if active.any():
                    k = np.where(active, abs(diff), -1).argmax()
                    yield pair, row, float(diff[k]), time[k]


def _profile_results(plan_, voltages, time, temp_c):
    for device in plan_.devices:
        for pair, row, signed, at in _peaks(device, voltages, time, temp_c):
            bound = plan_.bounds[device.model][pair]["max_v"]
            if row == "SOA.7":
                bound = 0.30
            warning = 1.6 if "_lv_" in device.model or pair in ("vbs", "vbd") else 3.0
            yield {
                "device": device.name, "model": device.model, "pair": pair, "row": row,
                "peak_v": abs(signed), "signed_v": signed, "t_peak_s": at,
                "status": "FAIL" if abs(signed) > bound + _ROUNDOFF_V else "PASS",
                "max_v": bound, "basis": "ratified" if row == "SOA.1" else "proposed",
                "model_limit_v": warning, "model_flag": abs(signed) > warning + _ROUNDOFF_V,
            }


def score(plan_: Plan, path: Path, rows: int | None, temp_c: float | None = None) -> dict:
    """The stress report of one point: verdict ``PASS``, ``FAIL`` (a sample
    over a bound) or ``ERROR`` (no trustworthy data; ``reason`` says why).
    ``PASS`` covers the enabled checks only. ``rows`` is
    :func:`reported_rows` of the run's output."""
    try:
        read = _profile_waveforms if plan_.profile else read_waveforms
        time, voltages = read(path, plan_.nodes + plan_.currents)
        if len(time) != rows:
            raise SoaError(f"waveform has {len(time)} rows but ngspice reported "
                           f"{'no single row count' if rows is None else rows}")
        slack = plan_.stop_time_s * 1e-6
        if time[0] > slack or time[-1] < plan_.stop_time_s - slack:
            raise SoaError(f"waveform covers {time[0]:g}..{time[-1]:g} s, "
                           f"not 0..{plan_.stop_time_s:g} s")
        if any(b <= a for a, b in zip(time, time[1:])):
            raise SoaError("waveform time is not increasing")
    except SoaError as exc:
        return {"verdict": "ERROR", "reason": str(exc), "results": []}
    zero = [0.0] * len(time)
    if plan_.profile:
        samples = {name: v.tolist() for name, v in voltages.items()}
        voltages[_GROUND] = voltages["out"] * 0
        measurements = traces.measure(plan_.profile, time, samples)
        results = list(_profile_results(plan_, voltages, time, temp_c))
        return {"verdict": "FAIL" if any(r["status"] == "FAIL" for r in results) else "PASS",
                "samples": len(time), "stop_time_s": plan_.stop_time_s,
                "measurements": measurements, "results": results}
    results = []
    for device in plan_.devices:
        for pair, (a, b) in PAIRS.items():
            va, vb = (voltages.get(device.nets[i], zero) for i in (a, b))
            peak, at = max((abs(x - y), t) for x, y, t in zip(va, vb, time))
            bound = plan_.bounds.get(device.model, {}).get(pair)
            status = "UNCHECKED" if bound is None else "FAIL" if peak > bound["max_v"] + _ROUNDOFF_V else "PASS"
            results.append({
                "device": device.name, "model": device.model, "pair": pair,
                "peak_v": peak, "t_peak_s": at, "status": status,
                "max_v": bound and bound["max_v"], "basis": bound and bound["basis"],
            })
    verdict = "FAIL" if any(r["status"] == "FAIL" for r in results) else "PASS"
    return {"verdict": verdict, "samples": len(time), "stop_time_s": plan_.stop_time_s,
            "results": results}


def failure_message(report: dict) -> str:
    """Why a non-``PASS`` report fails its point."""
    if report["verdict"] == "ERROR":
        return f"SOA data invalid: {report['reason']}"
    return "SOA violation: " + "; ".join(
        f"{r['device']} ({r['model']}) |{r['pair']}| peak {r['peak_v']:.6g} V "
        f"> {r['max_v']:g} V"
        for r in report["results"] if r["status"] == "FAIL")
