"""Gate-driver regressions using synthetic samples and the committed evidence."""

import csv
import importlib.util
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from harness import batch, cli, fleet, pdk, report, runner, soa, tables, testbench, traces
from tools import build_benches as benches
from tools import current_convergence, fleet_points, ramp_convergence, summarize

SIM = Path(__file__).resolve().parents[1]


class TraceTests(unittest.TestCase):
    def test_summary_rebuilds_from_committed_tables(self):
        self.assertEqual(summarize.main(["--check"]), 0)

    def test_soa_geometry_scope(self):
        devices = [line.lower().split() for line in benches.dut_lines() if line.startswith("X")]
        self.assertEqual(len(devices), 70)
        for fields in devices:
            model = fields[5]
            length = float(next(x[2:-1] for x in fields if x.startswith("l=") and x.endswith("u")))
            minimum = 0.13 if "_lv_" in model else 0.6 if model.endswith("nmos") else 0.5
            self.assertGreaterEqual(length, minimum, fields[0])

    def test_ringing_decks_and_grading_scope(self):
        for bench in benches.benches():
            tb = testbench.load(SIM / bench["slug"])
            if not bench["slug"].startswith("sw_"):
                continue
            ringing = bench["slug"].endswith("_l2")
            self.assertEqual(tb.soa["profile"], "switching")
            # The first argument sets the print step. Only tmax enforces §2.
            self.assertEqual(tb.analyses[0].split(), ["tran", "0.1n", "3.01u", "0", "100p"])
            for card in ("LOUT out load 2n", "VCL load cl 0", "LG vss_b vss_l 2n",
                         "LH vddh_b vddh_l 2n", "LESL vddh_b cb 1n", "CBOARD cb vss_b 100n",
                         "Evddh rep_vddh 0 vddh 0 1", "Ivddh rep_vddh 0 1m"):
                self.assertEqual(card in bench["spice"], ringing)
            for key in ("i_src", "i_sink", "i_st_r", "q_st_f"):
                self.assertEqual(key in tb.checks, not ringing)
            self.assertEqual(tb.checks["out_max"]["max"], 3.30)
            self.assertIn("proposed", tb.checks["out_min"]["description"])

    def test_edges_ignore_earlier_ringing_and_stop_at_next_input(self):
        t = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
        v = [-1, 1, -1, 1, -1, 1, -1, -1, -1, 1]
        self.assertEqual(traces.crossing(t, v, 4, 8, True), 4.5)
        self.assertIsNone(traces.crossing(t, v, 5, 8, True))
        self.assertIsNone(traces.crossing(t, v, 5, 8.5, True))

    def test_third_cycle_and_die_ground(self):
        time = [x * 1e-9 for x in (0, 2000, 2001, 2005.5, 2015.5, 2490, 2500, 2501,
                                    2505.5, 2515.5, 2990, 3000, 3001, 3010)]
        n = len(time)
        v = {node: [0] * n for node in ("pg", "ngf", "vhp", "vsn", "i(vcl)", "i(vsn)", "i(vsp)")}
        v.update(vss=[0.2] * n, vddl=[1.28] * n, vddh=[3.05] * n)
        v["in"] = [0.2] * 2 + [1.28] * 5 + [0.2] * 5 + [1.28] * 2
        v["out"] = [0.2] * 4 + [3.05] * 5 + [0.2] * 5
        values = traces.switching(time, v)
        for name in ("t_pd_r", "t_pd_f"):
            self.assertAlmostEqual(values[name] * 1e9, 10)
        for name in ("t_rise", "t_fall"):
            self.assertAlmostEqual(values[name] * 1e9, 8)
        self.assertAlmostEqual(values["out_max"], 2.85)
        self.assertAlmostEqual(values["out_min"], 0)
        v["out"] = [0.2] * n
        self.assertNotIn("t_pd_r", traces.switching(time, v))
        v["out"] = [3.05] * n
        self.assertNotIn("t_pd_f", traces.switching(time, v))

    def test_shoot_through_uses_entire_half_cycle(self):
        t = [x * 1e-9 for x in (0, 20.9999, 21, 24, 24.0001, 499.9999, 500)]
        q, peak = traces.shoot_through(t, [0, 0, 0.06, 0.06, 0, 0, 0.2], 0, t[-1])
        self.assertAlmostEqual(q * 1e9, 0.18, places=4)
        self.assertEqual(peak, 0.06)

    def test_absent_rail_averages_sample_magnitudes_and_retains_polarity(self):
        for bench in benches.benches():
            if not bench["slug"].startswith("seq_"):
                continue
            tb = testbench.load(SIM / bench["slug"])
            source = "vh" if "vddh" in tb.name else "vl"
            rail = "h" if source == "vh" else "l"
            self.assertIn(f"let mag_{rail} = abs(i({source}))", tb.analyses)
            self.assertTrue(any(a.startswith(f"meas tran i_{rail}_dc_on avg mag_{rail} ")
                                for a in tb.analyses))
            log = "".join(f"m_{k} = 0\n" for k in tb.measure)
            pt = summarize.GRID[0]
            r = runner.collect_point(tb, pt, log + "m_signed_absent_min = -1e-12\n", None, 0)
            self.assertEqual(r.status, "ok")
            self.assertEqual(r.measurements["signed_absent_min"], -1e-12)
            bad = runner.collect_point(tb, pt, log + "m_i_in_dc_on = -1e-12\n", None, 0)
            self.assertEqual(bad.status, "failed")
            self.assertIn("negative current magnitude", bad.message)

    def test_current_comparison_uses_the_recorded_max_step(self):
        cc = current_convergence
        for bench in cc.POINTS:
            tb = testbench.load(SIM / bench)
            baseline, *repeats = cc.variants(tb)
            if bench.startswith("sw_"):
                self.assertEqual(baseline, ("gear-100p", tb))
                for setting, variant in repeats:
                    self.assertIn(variant.analyses[0].split()[-1], ("50p", "75p", "100p"))
                    self.assertEqual(setting, cc.baseline_setting(variant))
            else:
                self.assertEqual(baseline, ("gear-1n", tb))
            self.assertNotIn(baseline[0], [setting for setting, _ in repeats])

    def test_current_comparison_covers_grid_extrema_and_quiet_intervals(self):
        cc = current_convergence
        self.assertEqual(cc.render(cc.CSV.read_text()), cc.REPORT.read_text())
        for bench, ids in cc.POINTS.items():
            record = max((SIM / bench / "records").glob("*.md"))
            points = summarize.load_points(SIM / bench / "corners" / record.stem)
            self.assertEqual(len(points), 45)
            self.assertTrue(all(p["status"] == "ok" for p in points.values()))
            m = {k: p["measurements"] for k, p in points.items()}
            if bench.startswith("sw_"):
                for point in points.values():
                    self.assertGreaterEqual(point["soa"]["samples"], 30101)
            if bench.endswith("_l2"):
                for cid, values in m.items():
                    if abs(values["out_max"] - 3.30) < .010:
                        self.assertIn(cid, ids)
                self.assertIn(max(m, key=lambda k: m[k]["out_max"]), ids)
            elif bench.endswith("_l0"):
                self.assertIn(min(m, key=lambda k: m[k]["dt_f"]), ids)
                for key in ("q_st_r", "q_st_f", "i_st_r", "i_st_f"):
                    self.assertIn(max(m, key=lambda k: m[k][key]), ids)
                for values in m.values():
                    for source in ("signed_vsp", "signed_vsn"):
                        lo, hi = values[source + "_min"], values[source + "_max"]
                        self.assertLessEqual(lo, hi)
                        self.assertLess(hi - lo, 1e-9)
            else:
                rail = "i_h" if "vddh" in bench else "i_l"
                for values in m.values():
                    for k in ("i_in_dc_on", "i_in_dc_off", rail + "_dc_on"):
                        self.assertGreaterEqual(values[k], 0)
                    self.assertLessEqual(values["signed_absent_min"], values["signed_absent_max"])

    def test_current_comparison_rejects_missing_stale_and_disagreeing_cases(self):
        cc = current_convergence
        with cc.CSV.open() as f:
            rows = list(csv.DictReader(f))
        with self.assertRaisesRegex(ValueError, "missing"):
            cc.validate(rows[:-1])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            cc.validate([rows[0], *rows])
        with self.assertRaisesRegex(fleet.FleetError, "deck"):
            cc.validate([dict(rows[0], deck_sha256="bogus")])
        with self.assertRaisesRegex(ValueError, "baseline"):
            cc.validate([dict(rows[0], out_max="1")])
        case = next(r for r in rows if r["bench"] == "sw_full_l2" and r["point"] == "fs_125c_3.15v"
                    and r["setting"] != "gear-100p" and r["status"] == "ok")
        for status in ("step failure", "terminated"):
            with self.assertRaisesRegex(ValueError, "aborted measurement"):
                cc.validate([dict(case, status=status)])
        with self.assertRaisesRegex(ValueError, "baseline"):
            cc.validate([dict(rows[0], xul1n_vds="0")])
        case["out_max"] = "3.31"
        with self.assertRaisesRegex(ValueError, "unresolved grades"):
            cc.validate(rows)

    def test_event_relative_uvlo_for_both_rails(self):
        for rail, top, release, assertion in (("vddl", 1.08, 0.98, 0.85), ("vddh", 2.85, 2.55, 2.4)):
            with self.subTest(rail=rail):
                t = [0, 1e-3, 1.00001e-3, 1.1e-3, 1.2e-3, 2e-3,
                     2.0004e-3, 2.00051e-3, 2.03e-3, 2.05e-3, 3e-3]
                v = {"vddh": [3.0] * len(t), "out": [0, .21, 2.55, 2.6, 2.6, 1, 0, 0, 2, 0, 0]}
                v[rail] = [0, release, release + 1e-5, top, top, assertion,
                           assertion - .0004, assertion - .00051, assertion - .03, assertion - .05, 0]
                m = traces.ramp(t, v, rail)
                self.assertEqual((m["v_hr"], m["v_hf"]), (release, assertion))
                self.assertEqual(m["vout_pre"], 0)
                self.assertEqual(m["vout_post"], 2)  # reassertion must not move the window
                self.assertAlmostEqual(m["t_compl"] * 1e9, 10)
                v["out"][3] = 0
                self.assertLess(traces.ramp(t, v, rail)["compl_min"], 0)
                v["out"] = [0, 0.5] + [0] * (len(t) - 2)
                self.assertNotIn("t_compl", traces.ramp(t, v, rail))
                v["out"] = [0.2] * len(t)
                self.assertNotIn("v_hr", traces.ramp(t, v, rail))

    def test_detector_trip_is_separate_from_output_release(self):
        """The output may wait for the level shifter long after uvok goes high."""
        t = [0, .5e-3, .68e-3, .7e-3, .88e-3, .89e-3, 1.2e-3, 2e-3, 2.5e-3, 2.6e-3, 3.2e-3]
        v = {"vddh": [3.0] * 11, "vddl": [0, .5, .68, .7, .88, .89, 1.2, 1.2, .7, .6, 0],
             "uvok": [0, 3, 0, 3, 3, 3, 3, 3, 3, 0, 0],  # an early glitch is not the trip
             "a": [3, 3, 3, 3, 0, 0, 0, 0, 0, 0, 0], "b": [0, 0, 0, 0, 3, 3, 3, 3, 3, 3, 3],
             "out": [0, 0, 0, 0, .3, 3, 3, 3, 3, 0, 0]}
        m = traces.ramp(t, v, "vddl")
        self.assertEqual((m["v_det_r"], m["v_hr"], m["v_det_f"], m["v_hf"]), (.7, .88, .6, .6))
        self.assertEqual(m["v_ba_det"], -3)
        self.assertAlmostEqual(m["t_event_step"], .18e-3)  # .70 to .88 ms at release
        v["uvok"] = [0] * 11
        self.assertNotIn("v_det_r", traces.ramp(t, v, "vddl"))

    def test_vddl_ramps_preset_both_shifter_states(self):
        for bench in benches.benches():
            slug = bench["slug"]
            if not slug.startswith("uv"):
                continue
            self.assertIn(f" 0 {benches.RAMP_MAX_STEP}", bench["tb"]["analyses"][0])
            self.assertEqual(bench["tb"]["options"], list(benches.RAMP_OPTIONS))
            self.assertIn("method=gear", bench["tb"]["options"])
            self.assertIn("Euvok rep_uvok 0 uvok 0 1", bench["spice"])
            preset = [line for line in bench["spice"].splitlines() if line.startswith(".ic")]
            expected = ([] if slug.startswith("uvh") else
                        [".ic v(a)=0 v(b)='vdd_val'"] if slug.endswith("_on") else
                        [".ic v(a)='vdd_val' v(b)=0"])
            self.assertEqual(preset, expected)

    def test_detector_summary_counts_masked_trips_and_rejects_coarse_events(self):
        points = {"example": {"status": "ok", "measurements": {
            "v_det_r": .65, "v_hr": .86, "t_event_step": 1e-10}}}
        text = summarize.ramp_diagnostics(points, benches.RAMP_CHECKS_L)
        self.assertIn("masks a low detector trip at 1 point", text)
        points["example"]["measurements"]["t_event_step"] = 25e-9
        with self.assertRaisesRegex(ValueError, "unresolved"):
            summarize.ramp_diagnostics(points, benches.RAMP_CHECKS_L)

    def test_convergence_report_rebuilds(self):
        rc = ramp_convergence
        with rc.CSV.open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 276)
        self.assertEqual({tuple(r[k] for k in rc.KEY) for r in rows}, set(rc.cases()))
        self.assertEqual(rc.render(), rc.REPORT.read_text())

    def test_convergence_baseline_matches_the_recorded_grid(self):
        rc = ramp_convergence
        with rc.CSV.open() as f:
            rows = list(csv.DictReader(f))
        for bench, ids in rc.POINTS.items():
            record = max((SIM / bench / "records").glob("*.md"))
            points = summarize.load_points(SIM / bench / "corners" / record.stem)
            baseline = [r for r in rows if r["bench"] == bench and r["start"] != "free"
                        and r["method"] == "gear" and r["max_step"] == benches.RAMP_MAX_STEP]
            self.assertCountEqual([r["point"] for r in baseline], ids)
            for row in baseline:
                point = points[row["point"]]
                self.assertEqual(row["deck_sha256"], point["scoring"]["deck_sha256"])
                self.assertEqual(row["status"], point["soa"]["verdict"])
                for key in rc.MEASUREMENTS:
                    self.assertEqual(row[key], f"{point['measurements'][key]:.10g}")

    def test_convergence_check_rejects_incomplete_duplicate_or_stale_cases(self):
        rc = ramp_convergence
        with rc.CSV.open() as f:
            row = next(csv.DictReader(f))
        with self.assertRaisesRegex(ValueError, "missing"):
            rc.validate([row])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            rc.validate([row, row])
        with self.assertRaisesRegex(fleet.FleetError, "different deck"):
            rc.validate([dict(row, deck_sha256="bad")])
        for field, value in (("status", "ERROR"), ("v_det_r", "nan"), ("t_event_step", "2.5e-8")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                rc.validate([{**row, field: value}])

    def test_collection_refuses_foreign_or_aborted_run_before_writing(self):
        rc = ramp_convergence
        key, (tb, pt) = next(iter(rc.cases().items()))
        bench, cid, *label = key
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(rc, "CSV", Path(tmp) / "data.csv"):
            rc.CSV.write_text("preserve prior evidence")
            folder = Path(tmp) / bench / "-".join(label)
            failed = runner.PointResult(pt, "error", message="timed out",
                                        soa={"verdict": "ERROR", "reason": "timed out", "results": []})
            path = fleet.save(folder, tb, rc.pinned_deck_pdk(), failed, "ngspice-47", "a" * 40)
            with self.assertRaisesRegex(ValueError, "incomplete simulation"):
                rc.collect(Path(tmp))
            data = json.loads(path.read_text())
            path.write_text(json.dumps(dict(data, deck_sha256="bogus")))
            with self.assertRaisesRegex(fleet.FleetError, "different deck"):
                rc.collect(Path(tmp))
            self.assertEqual(rc.CSV.read_text(), "preserve prior evidence")

    def test_fleet_pdk_marker_and_preflight(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            models = pdk.Pdk("sg13g2", root, "ihp-sg13g2", "test", ())
            marker = root / ".pdk-store.json"
            marker.write_text('{"version":"0.3.0"}')
            self.assertEqual(models.version, "0.3.0")
            for bad in ('{"version":1}', '{"version":" "}', 'invalid', '[]',
                        '{"version":"0.2.0","version":"0.3.0"}'):
                marker.write_text(bad)
                self.assertEqual(models.version, "unknown")
            with mock.patch("sys.argv", ["fleet_points.py", "grid", "uvl_track"]), \
                    mock.patch.object(pdk, "find_pdk", return_value=models), \
                    mock.patch.object(runner, "ngspice_version", return_value="ngspice-47"), \
                    mock.patch.object(fleet_points.osdi, "check") as osdi_check, mock.patch("sys.stderr"):
                self.assertEqual(fleet_points.main(), 3)
                osdi_check.assert_not_called()

    def test_fleet_validates_stress_before_issuing_a_verdict(self):
        tb = testbench.load(SIM / "uvl_track")
        pt = next(p for p in summarize.GRID if p.corner_id == "tt_-40c_3.15v")
        models = ramp_convergence.pinned_deck_pdk()
        # Reconstitute the returned report for a real, complete stress failure.
        bundle = SIM / tb.name / "corners" / max((SIM / tb.name / "records").glob("*.md")).stem
        point = summarize.load_points(bundle)[pt.corner_id]
        with (bundle / "stress.csv").open() as f:
            rows = [r for r in csv.DictReader(f) if r.pop("corner_id") == pt.corner_id]
        for row in rows:
            for key in ("peak_v", "signed_v", "max_v", "t_peak_s", "model_limit_v"):
                row[key] = float(row[key])
            row["model_flag"] = row["model_flag"] == "True"
        stress = dict(point["soa"], results=rows, measurements=point["measurements"])
        self.assertEqual(stress["verdict"], "FAIL")
        with tempfile.TemporaryDirectory() as tmp:
            log = Path(tmp) / "run.log"
            log.write_text(f"length(time) = {stress['samples']}\n")
            done = runner.PointResult(pt, "ok", soa=stress, log_path=log)
            path = fleet.save(Path(tmp), tb, models, done, "ngspice-47", "b" * 40)
            imported, = fleet.load_results(tb, models, [pt], Path(tmp))
            self.assertEqual(imported.as_dict()["scoring"]["commit"], "b" * 40)
            self.assertEqual(imported.status, "ok")
            self.assertEqual(imported.measurements, point["measurements"])
            analysis = report.analyze_results(tb, [pt], [imported])
            self.assertEqual(report.result_verdict(analysis, 1), "fail")
            self.assertTrue(any(f["kind"] == "stress" for f in analysis["failures"]))
            data = json.loads(path.read_text())
            missing_pair = [r for r in rows if (r["device"], r["pair"]) != ("xiinp", "vgs")]
            for bad in (None, dict(stress, verdict="UNKNOWN"), dict(stress, verdict="PASS"),
                        dict(stress, verdict="PASS", results=[]), dict(stress, results=missing_pair),
                        dict(stress, results=rows + rows[:1]), dict(stress, samples=3)):
                with self.assertRaises(fleet.FleetError):
                    path.write_text(json.dumps(dict(data, stress=bad)))
                    fleet.load_results(tb, models, [pt], Path(tmp))
            for key, value in (("signed_v", -rows[0]["signed_v"]), ("peak_v", float("nan")),
                               ("row", "SOA.1"), ("max_v", 10), ("model", "sg13_hv_nmos"),
                               ("status", "FAIL"), ("t_peak_s", 1.0)):
                changed = [dict(rows[0], **{key: value}), *rows[1:]]
                path.write_text(json.dumps(dict(data, stress=dict(stress, results=changed))))
                with self.subTest(key=key), self.assertRaises(fleet.FleetError):
                    fleet.load_results(tb, models, [pt], Path(tmp))
            path.write_text(json.dumps(data))
            tb.soa["bounds"]["sg13_hv_nmos"]["vds"]["max_v"] = 3.0
            with self.assertRaisesRegex(fleet.FleetError, "scoring code or limits"):
                fleet.load_results(tb, models, [pt], Path(tmp))

    def test_local_record_supplies_a_valid_convergence_baseline(self):
        bench = "seq_vddh_absent_toggle"
        models = ramp_convergence.pinned_deck_pdk()
        pt = summarize.GRID[0]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / bench
            shutil.copytree(SIM / bench / "testbench", root / "testbench")
            tb = testbench.load(root)
            values = dict.fromkeys(tb.measure, 0.0)
            result = runner.PointResult(pt, "ok", values)
            git = dict(commit="a" * 40, branch="test", short="aaaaaaa", dirty=False)
            with mock.patch.object(cli, "_resolve_pdk", return_value=models), \
                    mock.patch.object(cli, "_toolchain_preflight", return_value=("ngspice-47", {})), \
                    mock.patch.object(cli, "git_provenance", return_value=git), \
                    mock.patch.object(cli, "build_grid", return_value=[pt]), \
                    mock.patch.object(cli, "run_grid", return_value=[result]), mock.patch("sys.stdout"):
                self.assertEqual(cli.main(["run", str(root), "--num-threads", "1",
                                           "--subset-reason", "Local baseline test"]), 0)
            bundle, = (root / "corners").iterdir()
            point = summarize.load_points(bundle)[pt.corner_id]
            source = point["scoring"]
            self.assertEqual(source["ngspice"], "ngspice-47")
            self.assertEqual(source["commit"], fleet.source_commit(git))
            fleet.validate_source(tb, models, pt, source, bundle)
            self.assertNotEqual(source["deck_sha256"], fleet.deck_sha256(tb, models, pt, 2))
            # Exercise --collect with this local record as its only input.
            cc = current_convergence
            key = (bench, pt.corner_id, "gear-1n")
            with mock.patch.object(cc, "cases", return_value=[(key, tb, pt, point)]):
                row, = csv.DictReader(cc.collect(root / "refinements").splitlines())
            self.assertEqual({k: row[k] for k in cc.SOURCE}, source)

    def test_fleet_results_refuse_another_deck_or_simulator(self):
        tb, pt = testbench.load(SIM / "iq"), summarize.GRID[0]
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
                fleet, "batch_deck_text", return_value="deck"):
            base = Path(tmp)
            log = base / "raw.log"
            log.write_text("".join(f"m_{k} = 1e-6\n" for k in tb.measure))
            done = runner.PointResult(pt, "ok", log_path=log)
            path = fleet.save(base / "r", tb, None, done, "ngspice-47", "a" * 40)
            self.assertEqual(fleet.load_results(tb, None, [pt], base / "r")[0].status, "ok")
            with self.assertRaises(fleet.FleetError):
                fleet.load_results(tb, None, summarize.GRID[:2], base / "r")
            data = json.loads(path.read_text())
            path.write_text(json.dumps({**data, "deck_sha256": "0"}))
            with self.assertRaises(fleet.FleetError):
                fleet.load_results(tb, None, [pt], base / "r")
            (base / "r" / "other.json").write_text(json.dumps({**data, "ngspice": "ngspice-46"}))
            with self.assertRaises(fleet.FleetError):
                fleet.simulator(base / "r")

    def test_thermal_scope_and_fail_closed_grading(self):
        self.assertEqual(summarize.unit("iq_l_in1"), "A")
        for key in ("i_src", "i_sink"):
            rows = list(summarize.grade({}, benches.SW_CHECKS, key))
            self.assertEqual(sum(r[2] for r in rows), 15)
        for key in ("t_pd_r", "t_rise", "t_fall"):
            data = {p.corner_id: {"status": "ok", "measurements": {key: v}}
                    for p, v in zip(summarize.GRID, (-1.5e-6, 0, float("nan"), 1e-9))}
            rows = list(summarize.grade(data, benches.SW_CHECKS, key))
            self.assertEqual(len(rows), 45)
            self.assertEqual(sum(r[4] == "FAIL" for r in rows), 44)

    def test_temperature_filter_must_match_sweep_and_requested_grid(self):
        bench = benches.iq()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "testbench"
            folder.mkdir()
            (folder / "iq.spice").write_text(bench["spice"])
            bench["tb"]["checks"]["iq_h_in0"]["at_temp_c"] = 25
            (folder / "tb.json").write_text(json.dumps(bench["tb"]))
            with self.assertRaisesRegex(ValueError, "at_temp_c.*absent"):
                testbench.load(tmp)
        tb = testbench.load(SIM / "iq")
        cold = [p for p in summarize.GRID if p.temp_c == -40]
        results = [runner.PointResult(p, "ok", dict.fromkeys(tb.measure, 1.0)) for p in cold]
        analysis = report.analyze_results(tb, cold, results)
        self.assertEqual(report.result_verdict(analysis, len(cold)), "fail")
        self.assertEqual(analysis["failures"][0]["kind"], "at_temp_c")

    @unittest.skipUnless(importlib.util.find_spec("numpy"), "NumPy needed to simulate P45 traces")
    def test_forward_bias_can_fail_despite_larger_reverse_peak(self):
        import numpy as np

        for mos, sign in (("nmos", 1), ("pmos", -1)):
            device = soa.Device("x1", "sg13_hv_" + mos, ("d", "g", "s", "b"))
            v = {"s": np.zeros(4), "d": np.zeros(4), "g": sign * np.array([0, 3.15, 2, -1]),
                 "b": sign * np.array([0, -2, .31, 0])}
            plan = soa.Plan((device,), benches.SOA_BOUNDS, 3, "vddh")
            rows = {(r["pair"], r["row"]): r for r in soa._profile_results(plan, v, [0, 1, 2, 3], 27)}
            for pair in ("vbs", "vbd"):
                self.assertEqual(rows[pair, "SOA.6"]["status"], "PASS")
                self.assertEqual(rows[pair, "SOA.7"]["status"], "FAIL")
                self.assertEqual(rows[pair, "SOA.7"]["signed_v"], sign * .31)
            self.assertTrue(rows["vgs", "SOA.1"]["model_flag"])
            self.assertEqual(rows["vgs", "SOA.1"]["status"], "PASS")
            self.assertIn(("vgs", "SOA.9"), rows)
            self.assertIn(("vds", "SOA.4"), rows)
            self.assertIn(("vds", "SOA.5"), rows)

    def test_failed_batch_unit_fails_even_if_it_printed_scalars(self):
        tb = testbench.load(SIM / "iq")
        pt = summarize.GRID[0]
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            unit = base / pt.corner_id
            unit.mkdir()
            (unit / "stdout.bin").write_text("".join(f"m_{k} = 0\n" for k in tb.measure))
            results = batch.collect(tb, None, [pt], {"units": [{"id": pt.corner_id, "status": "failed"}]},
                                    base, base, None)
        self.assertNotEqual(results[0].status, "ok")

    def test_derived_evidence_preserves_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            result = runner.PointResult(summarize.GRID[0], "failed", message="test failure",
                                        soa={"verdict": "ERROR", "reason": "truncated", "results": []})
            record = {"points": [result.as_dict()]}
            tables.write(record, folder)
            point, = json.loads((folder / "points.json").read_text())
            self.assertEqual(point["message"], "test failure")
            self.assertEqual(point["soa"]["reason"], "truncated")
            with self.assertRaises(FileExistsError):
                tables.write(record, folder)

    def test_incomplete_checkout_never_overwrites_summary(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(summarize, "SIM_DIR", Path(tmp)):
            path = Path(tmp) / "p45-summary.md"
            path.write_text("retain me")
            with mock.patch("sys.stderr"):
                self.assertEqual(summarize.main([]), 1)
            self.assertEqual(path.read_text(), "retain me")


if __name__ == "__main__":
    unittest.main()
