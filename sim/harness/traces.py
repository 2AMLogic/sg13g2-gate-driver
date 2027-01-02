"""Section 2–4 measurements on validated ngspice solver samples (SI units)."""

from bisect import bisect_left, bisect_right


def ramp(time, volts, rail):
    """Thresholds are first *samples*, with no interpolation or re-arming."""
    swept, out = volts[rail], volts["out"]
    half = [v / 2 for v in volts["vddh"]]
    top = max(swept)
    # Locate the PWL dwell on the swept ideal source, independent of LL/NOM/HH.
    start = next(i for i, v in enumerate(swept) if v >= top - 1e-12)
    end = max(i for i, v in enumerate(swept) if v >= top - 1e-12)
    release = next((i for i in range(start + 1) if out[i] > 0.20), None)
    assertion = next((i for i in range(end + 1, len(time)) if out[i] < half[i]), None)
    values = {}
    events = [release, assertion]
    if {"uvok", "a", "b"} <= volts.keys():
        # Detector trip, separate from OUT: the last upward VDDH/2 crossing of
        # uvok before the dwell ends, and the first downward one after it.
        ok = [v >= h for v, h in zip(volts["uvok"], half)]
        if ok[end]:
            trip = end
            while trip and ok[trip - 1]:
                trip -= 1
            values["v_det_r"] = swept[trip]
            # Level-shifter state at the trip: b - a > 0 lets OUT go high.
            values["v_ba_det"] = volts["b"][trip] - volts["a"][trip]
            lost = next((i for i in range(end + 1, len(time)) if not ok[i]), None)
            events.extend([trip, lost])
            if lost is not None:
                values["v_det_f"] = swept[lost]
    if release is not None:
        values.update(t_release=time[release], v_hr=swept[release])
        if release:
            values["vout_pre"] = max(out[:release])
        done = next((i for i in range(release, end + 1) if out[i] >= half[i]), None)
        events.append(done)
        if done is not None:
            values["t_compl"] = time[done] - time[release]
            values["compl_min"] = min(out[i] - half[i] for i in range(done, end + 1))
    if assertion is not None:
        values.update(t_falling=time[assertion], v_hf=swept[assertion])
        if release is not None:
            values["hyst"] = swept[release] - swept[assertion]
        low = next((i for i in range(assertion, len(time)) if out[i] <= 0.20), None)
        events.append(low)
        if low is not None:
            values["t_assert"] = time[low] - time[assertion]
        post = bisect_left(time, time[assertion] + 500e-9)
        if post < len(time):
            values["vout_post"] = max(out[post:])
    # Report the actual solver interval across each threshold, including
    # the detector even if OUT must wait for the level shifter.
    if len(events) == 6 and all(events):
        values["t_event_step"] = max(time[i] - time[i - 1] for i in events)
    return values


def crossing(time, signal, start, stop, rising):
    """First directed zero crossing in [start, stop), linearly interpolated."""
    for i in range(max(1, bisect_left(time, start)), min(len(time), bisect_left(time, stop) + 1)):
        a, b = signal[i - 1], signal[i]
        crossed = a < 0 <= b if rising else a > 0 >= b
        if crossed:
            at = time[i - 1] - a / (b - a) * (time[i] - time[i - 1])
            if start <= at < stop:
                return at
    return None


def interpolate(time, signal, at):
    i = bisect_left(time, at)
    if time[i] == at:
        return signal[i]
    fraction = (at - time[i - 1]) / (time[i] - time[i - 1])
    return signal[i - 1] + fraction * (signal[i] - signal[i - 1])


def shoot_through(time, current, start, stop):
    """Positive current in the off leg over the entire input half-cycle."""
    inside = range(bisect_right(time, start), bisect_left(time, stop))
    xs = [start, *(time[i] for i in inside), stop]
    ys = [interpolate(time, current, start), *(current[i] for i in inside),
          interpolate(time, current, stop)]
    charge = 0.0
    for x, y, a, b in zip(xs, xs[1:], ys, ys[1:]):
        # Clip the line segment at its zero, not just the endpoint voltages.
        width = y - x
        if a * b < 0:
            width *= max(a, b) / abs(b - a)
        charge += width * (max(0, a) + max(0, b)) / 2
    return charge, max(0, max(ys[:-1]))


def switching(time, volts):
    """Third-cycle crossings, dead times, and current windows at the macro."""
    pins = {pin: [v - g for v, g in zip(volts[pin], volts["vss"])]
            for pin in ("in", "vddh", "vddl", "out")}
    values = {}
    for name, samples in pins.items():
        values[name + "_min"] = min(samples)
        values[name + "_max"] = max(samples)
    gap = [v - h for v, h in zip(pins["out"], pins["vddh"])]
    values["out_max_gap"] = max(gap)
    values["v_hi_gap"] = interpolate(time, gap, 2.49e-6)
    values["v_lo"] = interpolate(time, pins["out"], 2.99e-6)
    mid = [v - l / 2 for v, l in zip(pins["in"], pins["vddl"])]
    # VIN's third rise starts at 2 us, fall at 2.5 us and next rise at 3 us.
    edges = [crossing(time, mid, t, t + 1e-9, up)
             for t, up in ((2e-6, True), (2.5e-6, False), (3e-6, True))]
    levels = {f: [v - f * h for v, h in zip(pins["out"], pins["vddh"])]
              for f in (0.1, 0.5, 0.9)}
    ng = [abs(g - s) - 0.4 for g, s in zip(volts["ngf"], volts["vsn"])]
    pg = [abs(g - s) - 0.4 for g, s in zip(volts["pg"], volts["vhp"])]
    for j, edge in enumerate(("r", "f")):
        start, stop = edges[j:j + 2]
        if start is None or stop is None:
            continue
        up = edge == "r"
        half = crossing(time, levels[0.5], start, stop, up)
        if half is not None:
            values["t_pd_" + edge] = half - start
        first, last = (0.1, 0.9) if up else (0.9, 0.1)
        a = crossing(time, levels[first], start, stop, up)
        if a is not None:
            b = crossing(time, levels[last], a, stop, up)
            if b is not None:
                values["t_rise" if up else "t_fall"] = b - a
        off = crossing(time, ng if up else pg, start, stop, False)
        on = crossing(time, pg if up else ng, start, stop, True)
        if off is not None and on is not None:
            values["dt_" + edge] = on - off
        load = volts["i(vcl)"][bisect_left(time, start):bisect_left(time, stop)]
        if load:
            values["i_src" if up else "i_sink"] = max(load) if up else -min(load)
        current = volts["i(vsn)" if up else "i(vsp)"]
        values["q_st_" + edge], values["i_st_" + edge] = shoot_through(time, current, start, stop)
    return values


#: A rail counts as released this far below its stored rising threshold. Stored
#: thresholds are rounded to 0.1 mV, and repeated runs differ by microvolts.
#: At 1 V/ms the guard is 100 ns. The falling threshold, which starts the
#: UVL.8 and UVL.10 clock, has no guard.
RELEASE_GUARD_V = 1e-4
ASSERT_WINDOW_S = 500e-9


def undervoltage(time, rail, rising, falling):
    """Section 3 state of one rail: (sample flags, falling-crossing times).
    Undervoltage from power-off to the rising threshold, and again from the
    falling threshold until the next rising one."""
    low, flags, falls = True, [], []
    for i, v in enumerate(rail):
        if low and v >= rising - RELEASE_GUARD_V:
            low = False
        elif not low and v <= falling:
            low = True
            # The rails are linear between samples, which can be 2 us apart.
            fraction = (rail[i - 1] - falling) / (rail[i - 1] - v)
            falls.append(time[i - 1] + fraction * (time[i] - time[i - 1]))
        flags.append(low)
    return flags, falls


def dwell(*rails):
    """First and last sample with every rail at its final supply value."""
    tops = [max(r) for r in rails]
    at = [i for i in range(len(rails[0])) if all(r[i] >= top - 1e-9 for r, top in zip(rails, tops))]
    return at[0], at[-1]


def sequence(time, volts):
    """UVL.7, UVL.8, UVL.10 and UVL.11 on one startup and shutdown."""
    out, vddh, vddl = (volts[n] for n in ("out", "vddh", "vddl"))
    limits = [volts[f"v({n})"][0] for n in ("vhr", "vhf", "vlr", "vlf")]
    h_low, h_falls = undervoltage(time, vddh, *limits[:2])
    l_low, l_falls = undervoltage(time, vddl, *limits[2:])
    first = min(h_falls + l_falls, default=None)
    values = {}
    if first is None or not h_falls or not l_falls:
        return values  # a rail never released or never fell
    graded = [o for t, o, h, l in zip(time, out, h_low, l_low)
              if (h or l) and not first <= t < first + ASSERT_WINDOW_S]
    values["vout_uv"] = max(graded)
    low = next((i for i in range(bisect_left(time, first), len(time)) if out[i] <= 0.20), None)
    if interpolate(time, out, first) <= 0.20:
        values["t_assert"] = 0.0  # OUT was already low at the crossing
    elif low is not None:
        values["t_assert"] = time[low] - first
    start, end = dwell(vddh, vddl)
    high = [i > l / 2 for i, l in zip(volts["in"], vddl)]
    wrong = [v < h - 0.05 if up else v > 0.05 for v, h, up in zip(out, vddh, high)]
    edges = [i for i in range(start + 1, end + 1) if high[i] != high[i - 1]]
    if edges:
        # OUT at the last sample before each IN midpoint is the settled level.
        seen, t_follow = {}, None
        for i in edges:
            if time[i] - time[start] < 400e-9:
                continue  # the first half-cycle began before the rail arrived
            if wrong[i - 1]:
                seen = {}
                t_follow = None
            else:
                seen.setdefault(high[i - 1], time[i - 1])
                if len(seen) == 2 and t_follow is None:
                    t_follow = time[i - 1] - time[start]
        if t_follow is not None:
            values["t_follow"] = t_follow
        settled = [i - 1 for i in edges if time[i - 1] >= time[start] + 10e-6]
    else:
        late = [i for i in range(start, end + 1) if wrong[i]]
        if not late:
            values["t_follow"] = 0.0
        elif late[-1] < end:
            values["t_follow"] = time[late[-1] + 1] - time[start]
        settled = [i for i in range(start, end + 1) if time[i] >= time[start] + 10e-6]
    ups = [out[i] - vddh[i] for i in settled if high[i]]
    downs = [out[i] for i in settled if not high[i]]
    if ups:
        values["v_hi_gap"] = min(ups)
    if downs:
        values["v_lo"] = max(downs)
    return values


def window(time, signal, start, stop):
    """Samples in (start, stop) with an interpolated one at each end."""
    inside = range(bisect_right(time, start), bisect_left(time, stop))
    return ([start, *(time[i] for i in inside), stop],
            [interpolate(time, signal, start), *(signal[i] for i in inside), interpolate(time, signal, stop)])


def mean(time, signal, start, stop):
    """Time average over [start, stop] of a piecewise-linear signal."""
    xs, ys = window(time, signal, start, stop)
    return sum((b - a) * (p + q) / 2 for a, b, p, q in zip(xs, xs[1:], ys, ys[1:])) / (stop - start)


def time_above(time, signal, level, start, stop):
    """Total time in [start, stop) above ``level``, interpolating each crossing."""
    total = 0.0
    for i in range(max(1, bisect_right(time, start)), min(len(time), bisect_left(time, stop) + 1)):
        a, b = signal[i - 1] - level, signal[i] - level
        width = time[i] - time[i - 1]
        if a > 0 and b > 0:
            total += width
        elif a > 0 or b > 0:
            total += width * max(a, b) / abs(b - a)
    return total


def absent(time, volts):
    """UVL.8 and the IN.2 backfeed rows with one rail held at 0 V."""
    lost = "l" if max(volts["vddl"]) <= 1e-9 else "h"
    swept = volts["vddh" if lost == "l" else "vddl"]
    _, end = dwell(swept)
    on, off = time[end], time[-1]
    values = {"out_max": max(volts["out"])}
    signals = {"in": volts["i(vin)"], lost: volts["i(vls)" if lost == "l" else "i(vhs)"]}
    # Each window ends 100 ns before its event, clear of the last IN edge.
    windows = {"on": (on - 400e-9, on - 100e-9), "off": (off - 410e-9, off - 110e-9)}
    high = [v > 0.66 for v in volts["in"]]
    edges = [time[i] for i in range(1, len(time)) if high[i] != high[i - 1]]
    for name, signal in signals.items():
        size = [abs(x) for x in signal]
        values[f"i_{name}_pk"] = max(size)
        for tag, span in windows.items():
            values[f"i_{name}_dc_{tag}"] = mean(time, size, *span)
            _, inside = window(time, signal, *span)
            values[f"signed_{name}_{tag}_min"] = min(inside)
            values[f"signed_{name}_{tag}_max"] = max(inside)
        # From 1 ns before each midpoint: the whole 1 ns edge belongs to it.
        spans = zip([e - 1e-9 for e in edges], [e - 1e-9 for e in edges[1:]] + [time[-1]])
        values[f"t_{name}_over"] = (max(time_above(time, size, 5e-6, a, b) for a, b in spans) if edges
                                    else time_above(time, size, 5e-6, time[0], time[-1]))
    return values


def step(time, volts):
    """UVL.10: 1 V/us fall through the threshold read on the matching ramp."""
    swept = max(("vddh", "vddl"), key=lambda n: max(volts[n]) - min(volts[n]))
    level = volts["v(thr)"][0]
    at = crossing(time, [v - level for v in volts[swept]], time[0], time[-1], False)
    start = dwell(volts[swept])[1]
    values = {"out_before_gap": volts["out"][start] - volts["vddh"][start]}
    if at is None:
        return values
    low = next((i for i in range(start, len(time)) if volts["out"][i] <= 0.20), None)
    if low is not None:
        values["t_assert"] = time[low] - at
    post = bisect_left(time, at + ASSERT_WINDOW_S)
    if post < len(time):
        values["vout_post"] = max(volts["out"][post:])
    values["v_end_margin"] = level - min(volts[swept])
    return values


#: UVL.9 bench: six rail states of 20 us from 4 us, IN low then high in each.
HOLD_START_S, HOLD_HALF_S, HOLD_STATES = 4e-6, 10e-6, 6


def hold(time, volts):
    """UVL.9: largest OUT over the last 5 us of each 10 us half-state."""
    values = {}
    for k in range(2 * HOLD_STATES):
        stop = HOLD_START_S + (k + 1) * HOLD_HALF_S - 0.1e-6
        inside = range(bisect_left(time, stop - 5e-6), bisect_right(time, stop))
        values[f"v_hold_{k // 2 + 1}_{'hi' if k % 2 else 'lo'}"] = max(volts["out"][i] for i in inside)
    return values


def measure(profile, time, volts):
    if profile in ("vddh", "vddl"):
        return ramp(time, volts, profile)
    return {"switching": switching, "sequence": sequence, "absent": absent,
            "step": step, "hold": hold}[profile](time, volts)
