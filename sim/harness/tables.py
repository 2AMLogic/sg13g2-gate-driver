"""Compact, append-only evidence derived from a recorded run."""

import csv
import json
import math

STRESS_FIELDS = ("corner_id", "device", "model", "pair", "row", "basis", "signed_v",
                 "peak_v", "t_peak_s", "max_v", "status", "model_limit_v", "model_flag")


def write(record, bundle):
    """Keep diagnostics and all measurements. Only waveforms, decks and logs stay local."""
    points = []
    for original in record["points"]:
        point = dict(original)
        point["measurements"] = {k: v if math.isfinite(v) else None
                                 for k, v in original["measurements"].items()}
        if original.get("soa"):
            point["soa"] = {k: v for k, v in original["soa"].items()
                            if k not in ("measurements", "results")}
            results = original["soa"]["results"]
            point["soa"]["pairs_by_bias"] = len(results)
            point["soa"]["violations"] = sum(r["status"] == "FAIL" for r in results)
        points.append(point)
    if any(p.get("soa") for p in points):
        with (bundle / "stress.csv").open("x", newline="") as f:
            writer = csv.DictWriter(f, STRESS_FIELDS, lineterminator="\n")
            writer.writeheader()
            for point in record["points"]:
                for pair in (point.get("soa") or {}).get("results", []):
                    writer.writerow(dict(corner_id=point["corner_id"], **pair))
    with (bundle / "points.json").open("x") as f:
        json.dump(points, f, indent=2, allow_nan=False)
        f.write("\n")
