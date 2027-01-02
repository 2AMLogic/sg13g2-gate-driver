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
