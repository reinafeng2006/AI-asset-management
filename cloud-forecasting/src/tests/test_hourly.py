"""What this file is for: synthetic checks of the hourly output (src/hourly.py; protocol v0.6 §5.3, D91, V3):
24 rows per run with the §5.3 columns, hourly sums equal to the daily runs.csv row (integers exactly, kWh within
1e-9) and to the existing 6-hour block rows, control_hod's 24 margins, re-simulated rows at capacity scale 0.1 and
target 0.0005 (V4, V5); and the stops: a daily row that does not add up, a run_id missing, repeated or already
written, a change in data/processed, params.yaml or src/simulator.py since the row's commit, a changed forecast
file, a dirty tree. Only runs_hourly.csv is written, through the unchanged simulator.interval_metrics. New (30 Nov
2026). Evening 30 Nov (D1 verification N1-N3): control_hod with 24 different margins, so a one-hour shift fails (N2);
servers-on hours against interval_metrics (N3); a BurstGPT run labelled 'dNNN-HH' and priced by
f1_analysis.hour_intensity (N1). Uses the runner tests' fake module and made-up demand that varies by hour in a temporary git repository;
no Azure data, no model run."""
import csv
import json
import hashlib
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from src import f1_analysis, hourly, resimulate, simulator  # noqa: E402
import test_runner as tr  # noqa: E402

LGBM = "lgbm_chat_f1_L10_c1.0_t0.01"
NAIVE = "naive_yday_chat_f1_L10_c1.0_t0.01"
HOD = "control_hod_chat_f1_L10_c1.0_t0.01"


class HourlyTests(unittest.TestCase):
    tearDown = tr.RunnerTests.tearDown
    run_runner, commit_results = tr.RunnerTests.run_runner, tr.RunnerTests.commit_results

    def setUp(self):
        tr.RunnerTests.setUp(self)
        # Demand that varies by hour and minute, so short minutes and spare servers are not all zero.
        idx = pd.date_range("2024-05-12", periods=5760, freq="1min", tz="UTC")
        tokens = np.asarray(60 * (1 + idx.hour % 4) + 7 * (idx.minute % 3))
        tokens[(idx.day == 15) & (idx.hour == 5) & (idx.minute < 10)] += 400   # a test-day burst: short minutes
        one = pd.DataFrame({"interval_start_utc": idx.strftime("%Y-%m-%dT%H:%M:%SZ"), "requests": 1,
                            "input_tokens": tokens, "output_tokens": 2 * tokens, "demand_tokens": tokens})
        one.to_csv(self.root / "data/processed/chat_1min.csv", index=False)
        sums = one[["requests", "input_tokens", "output_tokens", "demand_tokens"]].to_numpy().reshape(-1, 5, 4).sum(1)
        five = pd.DataFrame(sums, columns=["requests", "input_tokens", "output_tokens", "demand_tokens"])
        five.insert(0, "interval_start_utc", idx[::5].strftime("%Y-%m-%dT%H:%M:%SZ"))
        five.to_csv(self.root / "data/processed/chat_5min.csv", index=False)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "varying demand")
        with patch("builtins.print"):
            self.run_runner("naive_yday,control_hod,lgbm",
                            {"stat": tr.FakeModule(["naive_yday"]), "ml": tr.FakeModule(["lgbm"])})
        self.commit_results()

    # helpers -------------------------------------------------------------------------------------------------
    def hourly(self, *ids):
        with patch("builtins.print"):
            hourly.main(["--run-ids", ",".join(ids)])

    def out(self):
        return pd.read_csv(self.root / hourly.OUT_FILE)

    def runs(self):
        return pd.read_csv(self.root / "results/runs.csv").set_index("run_id")

    def snapshot(self):
        base = self.root / "results"
        return {p.relative_to(base).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(base.rglob("*")) if p.is_file()}

    def edit_daily(self, run, column, change):
        """Change one field of one runs.csv row, keeping every other byte's meaning (results/ is not guarded)."""
        path = self.root / "results/runs.csv"
        with path.open(newline="", encoding="utf-8") as s:
            rows = list(csv.DictReader(s))
        for r in rows:
            if r["run_id"] == run:
                r[column] = change(r[column])
        with path.open("w", newline="", encoding="utf-8") as s:
            w = csv.DictWriter(s, fieldnames=simulator.RUN_COLUMNS)
            w.writeheader()
            w.writerows(rows)

    def assert_stops(self, ids, message, exc=SystemExit):
        before = self.snapshot()
        with self.assertRaisesRegex(exc, message):
            self.hourly(*ids)
        self.assertEqual(self.snapshot(), before)        # nothing written

    # what it writes ------------------------------------------------------------------------------------------
    def test_24_rows_per_run_with_the_v06_columns(self):
        self.hourly(LGBM, NAIVE)
        out = self.out()
        self.assertEqual(list(out.columns), hourly.HOURLY_COLUMNS)
        self.assertEqual(list(out.columns), ["run_id", "hour_start", "clock", "servers_on_hours",
                                             "spare_server_hours", "short_minutes", "idle_kwh"])
        self.assertEqual(list(out["run_id"]), [LGBM] * 24 + [NAIVE] * 24)
        expected = pd.date_range("2024-05-15", periods=24, freq="h", tz="UTC").strftime("%Y-%m-%dT%H:%M:%SZ")
        self.assertEqual(list(out["hour_start"][:24]), list(expected))
        self.assertEqual(set(out["clock"]), {"utc"})

    def test_hourly_sums_equal_the_daily_row(self):
        self.hourly(LGBM, NAIVE, HOD)
        out, runs = self.out(), self.runs()
        for run, g in out.groupby("run_id"):
            day = runs.loc[run]
            self.assertEqual(int(g["short_minutes"].sum()), round(day["short_minute_pct"] * 1440))
            self.assertEqual(round(g["spare_server_hours"].sum() * 12), round(day["spare_server_hours"] * 12))
            self.assertLessEqual(abs(g["idle_kwh"].sum() - day["idle_kwh"]), 1e-9)
            np.testing.assert_allclose(g["idle_kwh"], g["spare_server_hours"] * 2)    # fixture idle_kw = 2
            self.assertTrue((g["servers_on_hours"] >= g["spare_server_hours"]).all())
        # The fixture is not trivial: some hours are short and some have spare servers.
        self.assertGreater(out["short_minutes"].sum(), 0)
        self.assertGreater(out["spare_server_hours"].sum(), 0)

    def test_hourly_rows_add_up_to_the_existing_six_hour_blocks(self):
        self.hourly(LGBM, HOD)
        out = self.out()
        blocks = pd.read_csv(self.root / "results/runs_blocks.csv", dtype={"block_utc": str})
        for run, g in out.groupby("run_id"):
            b = blocks[blocks["run_id"] == run].reset_index(drop=True)
            per_block = g.reset_index(drop=True).groupby(np.arange(24) // 6)
            self.assertEqual(list(per_block["short_minutes"].sum()), list(b["short_minutes"]))
            np.testing.assert_allclose(per_block["spare_server_hours"].sum(), b["spare_server_hours"], atol=1e-12)
            np.testing.assert_allclose(per_block["idle_kwh"].sum(), b["idle_kwh"], atol=1e-9)

    def test_recorded_margin_goes_through_unchanged_interval_metrics_only(self):
        with patch.object(simulator, "interval_metrics", wraps=simulator.interval_metrics) as im, \
                patch.object(simulator, "tune_margin") as tune, patch.object(simulator, "simulate") as sim:
            self.hourly(LGBM, HOD)
        self.assertEqual(im.call_count, 2)
        tune.assert_not_called()                          # no re-tuning
        sim.assert_not_called()                           # no new runs.csv row
        runs = self.runs()
        self.assertEqual(im.call_args_list[0].args[2], float(runs.loc[LGBM, "margin"]))
        hod = np.asarray(json.loads(runs.loc[HOD, "margin"]))   # 24 margins
        self.assertEqual(len(im.call_args_list[1].args[2]), 288)
        np.testing.assert_array_equal(im.call_args_list[1].args[2], hod[np.repeat(np.arange(24), 12)])

    def test_only_runs_hourly_is_written(self):
        before = self.snapshot()
        self.hourly(LGBM)
        after = self.snapshot()
        self.assertEqual(set(after) - set(before), {"runs_hourly.csv"})
        self.assertEqual({k: after[k] for k in before}, before)

    def test_resimulated_rows_at_scale_01_and_target_00005(self):
        # v0.6 §5.1: scale 0.1 main (V5) and 100% run as target 0.0005 (V4), from resimulate.py unchanged.
        with patch("builtins.print"):
            resimulate.main(["--series", "chat", "--fold", "1", "--lead", "10", "--versions", "naive_yday,lgbm",
                             "--shortage-target", "0.0005", "--capacity-scale", "0.1", "--approval", "D72"])
        self.commit_results()
        ids = [resimulate.run_id(v, "chat", 1, 10, 0.1, 0.0005) for v in ("naive_yday", "lgbm")]
        self.hourly(*ids)
        out, runs = self.out(), self.runs()
        for run in ids:
            g = out[out["run_id"] == run]
            self.assertEqual(len(g), 24)
            self.assertLessEqual(abs(g["idle_kwh"].sum() - runs.loc[run, "idle_kwh"]), 1e-9)

    def test_clock_is_trace_for_burstgpt(self):
        self.assertEqual(hourly.clock_of("chat"), "utc")
        self.assertEqual(hourly.clock_of("burstgpt"), "trace")

    def test_control_hod_24_different_margins_applied_by_hour(self):
        # N2: with 24 different margins, any shift of the hour mapping changes the hourly rows.
        row = dict(pd.read_csv(self.root / "results/runs.csv", dtype=str).set_index("run_id").loc[HOD])
        row["run_id"] = HOD
        margins = np.arange(24) * 300.0                         # one server-interval apart at capacity 1
        params = simulator._params()
        _, five, minutes, fc, chosen = simulator._day_inputs("chat", 1, "control_hod", 10, "test_day", params)
        m = simulator.interval_metrics(fc[chosen].to_numpy(), minutes, margins[five.index.hour], params["capacity"],
                                       params["idle_kw"])
        row.update(margin=json.dumps(margins.tolist()), short_minute_pct=repr(float(m["short_minute_pct"])),
                   spare_server_hours=repr(m["spare_server_hours"]), idle_kwh=repr(m["idle_kwh"]))
        out = pd.DataFrame(hourly.hourly_rows(row, params))
        hours = five.index.hour
        expected_on = [m["servers_on"][hours == h].sum() / 12 for h in range(24)]
        np.testing.assert_allclose(out["servers_on_hours"], expected_on, rtol=0, atol=1e-12)
        self.assertEqual(len(set(expected_on)), 24)              # every hour differs, so a shift would show
        shifted = margins[(five.index.hour + 1) % 24]
        m2 = simulator.interval_metrics(fc[chosen].to_numpy(), minutes, shifted, params["capacity"], params["idle_kw"])
        self.assertNotEqual([m2["servers_on"][hours == h].sum() / 12 for h in range(24)], expected_on)

    def test_servers_on_hours_match_interval_metrics(self):
        # N3: servers-on hours per hour equal interval_metrics' servers_on summed over that hour's 12 intervals.
        with patch.object(simulator, "interval_metrics", wraps=simulator.interval_metrics) as im:
            self.hourly(LGBM)
        on = simulator.interval_metrics(*im.call_args_list[0].args[:4])["servers_on"]   # same inputs, recomputed
        out = self.out()
        np.testing.assert_allclose(out["servers_on_hours"], on.reshape(24, 12).sum(axis=1) / 12, rtol=0, atol=1e-12)
        self.assertAlmostEqual(out["servers_on_hours"].sum() * 12, on.sum(), places=6)

    def test_burstgpt_hours_labelled_by_trace_day_and_priced(self):
        # N1: a BurstGPT run (trace clock, stand-in dates from day 0) gives 'dNNN-HH' rows that f1_analysis prices.
        proc = self.root / "data/processed"
        for res in (1, 5):
            df = pd.read_csv(proc / f"chat_{res}min.csv")
            t = pd.to_datetime(df["interval_start_utc"], utc=True) - pd.Timestamp("2024-05-12", tz="UTC")
            df["interval_start_utc"] = (pd.Timestamp("2001-01-01", tz="UTC") + t).dt.strftime("%Y-%m-%dT%H:%M:%SZ")
            df.to_csv(proc / f"burstgpt_{res}min.csv", index=False)
        folds = pd.read_csv(proc / "folds.csv")
        folds = pd.concat([folds, pd.DataFrame([dict(series="burstgpt", fold=1, train_start="2001-01-01",
                                                     train_end="2001-01-02", tune_day="2001-01-03",
                                                     test_day="2001-01-04")])])
        folds.to_csv(proc / "folds.csv", index=False)
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "burstgpt fixture")
        from src import common, runner
        with patch("builtins.print"), patch.object(common, "ROOT", str(self.root)):   # fake forecasts read these folds
            runner.main(["--series", "burstgpt", "--fold", "1", "--lead", "10", "--versions", "naive_yday",
                         "--repeats", "1", "--approval", "TEST"], root=self.root,
                        modules={"stat": tr.FakeModule(["naive_yday"])}, meter=tr.FakeMeter, idle=tr.fake_idle)
        self.commit_results()
        run = "naive_yday_burstgpt_f1_L10_c1.0_t0.01"
        self.hourly(run)
        out = self.out()
        g = out[out["run_id"] == run]
        self.assertEqual(list(g["hour_start"]), [f"d003-{h:02d}" for h in range(24)])
        self.assertEqual(set(g["clock"]), {"trace"})
        profiles = pd.DataFrame([dict(grid="ERCOT", day_type=d, local_hour=h, kg_per_mwh=100 + h + (50 if d ==
                                      "weekday" else 0)) for d in ("weekday", "nonweekday") for h in range(24)])
        kg = f1_analysis.hour_intensity(g, profiles, "ERCOT", {3: "weekday"})
        self.assertEqual(list(kg), [150.0 + h for h in range(24)])

    # stops ---------------------------------------------------------------------------------------------------
    def test_stops_if_daily_short_minutes_do_not_add_up(self):
        self.edit_daily(LGBM, "short_minute_pct", lambda v: repr(float(v) + 1 / 1440))
        self.assert_stops([LGBM], "short minutes do not add up")

    def test_stops_if_daily_spare_servers_do_not_add_up(self):
        self.edit_daily(LGBM, "spare_server_hours", lambda v: repr(float(v) + 1 / 12))
        self.assert_stops([LGBM], "spare server-intervals do not add up")

    def test_stops_if_daily_value_is_not_a_whole_count(self):
        self.edit_daily(LGBM, "spare_server_hours", lambda v: repr(float(v) + 0.01))
        self.assert_stops([LGBM], "not a whole count")

    def test_kwh_tolerance_is_1e9(self):
        self.edit_daily(LGBM, "idle_kwh", lambda v: repr(float(v) + 1e-6))
        self.assert_stops([LGBM, NAIVE], "idle_kwh differs")              # the good run is not written either
        self.edit_daily(LGBM, "idle_kwh", lambda v: repr(float(v) - 1e-6 + 5e-10))
        self.hourly(LGBM)                                                  # within 1e-9 passes
        self.assertEqual(len(self.out()), 24)

    def test_stops_if_recorded_margin_was_changed(self):
        self.edit_daily(LGBM, "margin", lambda v: repr(float(v) + 3000.0))
        with self.assertRaises(SystemExit):
            self.hourly(LGBM)
        self.assertFalse((self.root / hourly.OUT_FILE).exists())

    def test_append_only_and_duplicates_refused(self):
        self.hourly(LGBM)
        self.assert_stops([LGBM], "Already in runs_hourly.csv")
        self.assert_stops([NAIVE, NAIVE], "repeated")
        self.hourly(NAIVE)                                                 # a new run still appends
        self.assertEqual(list(self.out()["run_id"]), [LGBM] * 24 + [NAIVE] * 24)

    def test_missing_or_repeated_daily_row_refused(self):
        self.assert_stops(["lgbm_chat_f1_L10_c1.0_t0.02"], "missing")
        path = self.root / "results/runs.csv"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        path.write_text("".join(lines + [l for l in lines[1:] if l.startswith(LGBM + ",")]), encoding="utf-8")
        self.assert_stops([LGBM], "repeated")

    def test_stops_if_simulation_inputs_changed_since_the_row(self):
        params = self.root / "params.yaml"
        params.write_text(params.read_text(encoding="utf-8") + "# edited\n", encoding="utf-8")
        self.git("commit", "-q", "-am", "edit params")
        self.assert_stops([LGBM], "simulation inputs changed")

    def test_stops_if_forecast_file_changed(self):
        f = self.root / "results/forecasts/lgbm_chat_fold1_lead10.csv"
        f.write_text(f.read_text(encoding="utf-8").replace("300.0", "301.0", 1), encoding="utf-8")
        self.assert_stops([LGBM], "SHA-256 differs")

    def test_stops_on_a_dirty_tree(self):
        (self.root / "stray.py").write_text("x = 1\n", encoding="utf-8")
        self.assert_stops([LGBM], "Uncommitted changes", exc=RuntimeError)


if __name__ == "__main__":
    unittest.main()
