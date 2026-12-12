"""Tests for eval-framework/score.py."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("score", ROOT / "eval-framework" / "score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


def rec(task="t1", cond="baseline", run=1, tin=1000, tout=500, retries=2, minutes=30, q=None, comp=None, **extra):
    base = {"task_id": task, "condition": cond, "run": run, "tokens": {"input": tin, "output": tout},
            "retries": retries, "minutes": minutes,
            "quality": q or {"functionality": 3, "runnability": 3, "backend": 3, "frontend": 3,
                             "intent_fidelity": 3, "verification_honesty": 3},
            "compliance": comp or {}}
    base.update(extra)
    return base


class ValidationTests(unittest.TestCase):
    def test_valid_record_passes(self):
        self.assertEqual(score.validate(rec()), [])

    def test_missing_and_bad_fields_reported(self):
        self.assertTrue(score.validate({"task_id": "x"}))
        self.assertTrue(score.validate(rec(cond="other")))
        self.assertTrue(score.validate(rec(q={"functionality": 7})))
        self.assertTrue(score.validate(rec(q={"unknown": 3})))
        self.assertTrue(score.validate(rec(comp={"C99": True})))
        self.assertTrue(score.validate(rec(retries=-1)))


class MathTests(unittest.TestCase):
    def test_quality_score_scales_to_100(self):
        self.assertEqual(score.quality_score({k: 5 for k in score.QUALITY_WEIGHTS}), 100.0)
        self.assertEqual(score.quality_score({k: 0 for k in score.QUALITY_WEIGHTS}), 0.0)

    def test_null_dimensions_are_skipped_and_reweighted(self):
        q = {"functionality": 5, "runnability": 5, "backend": None, "frontend": None, "intent_fidelity": 5, "verification_honesty": 5}
        self.assertEqual(score.quality_score(q), 100.0)
        self.assertIsNone(score.quality_score({"backend": None}))

    def test_compliance_rate_ignores_not_applicable(self):
        self.assertEqual(score.compliance_rate({"C1": True, "C2": False, "C3": None}), (1, 2))

    def test_summary_means_and_token_efficiency(self):
        runs = [rec(tin=1000, tout=1000, retries=2, minutes=20), rec(tin=2000, tout=2000, retries=4, minutes=40, run=2)]
        s = score.summarize(runs)
        self.assertEqual(s["n"], 2)
        self.assertEqual(s["tokens_total_mean"], 3000)
        self.assertEqual(s["retries_mean"], 3)
        self.assertEqual(s["minutes_mean"], 30)
        self.assertEqual(s["quality_mean"], 60.0)
        self.assertEqual(s["tokens_per_quality_point"], 50.0)

    def test_compare_computes_deltas(self):
        runs = [rec(cond="baseline", tin=3000, tout=1000, retries=4, minutes=60),
                rec(cond="profile", tin=2000, tout=1000, retries=1, minutes=40,
                    q={k: 4 for k in score.QUALITY_WEIGHTS})]
        r = score.compare(runs)
        self.assertEqual(r["deltas"]["tokens_total_mean"]["change_pct"], -25.0)
        self.assertEqual(r["deltas"]["retries_mean"]["change_pct"], -75.0)
        self.assertGreater(r["deltas"]["quality_mean"]["change_pct"], 0)

    def test_pct_change_handles_zero_and_none(self):
        self.assertIsNone(score.pct_change(0, 5))
        self.assertIsNone(score.pct_change(None, 5))


class LoadingTests(unittest.TestCase):
    def test_examples_are_ignored_by_default(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "a.json").write_text(json.dumps(rec(example=True)))
            (d / "b.json").write_text(json.dumps(rec(run=2)))
            runs, problems = score.load_runs(d)
            self.assertEqual(len(runs), 1)
            self.assertEqual(problems, [])
            self.assertEqual(len(score.load_runs(d, include_examples=True)[0]), 2)

    def test_bad_records_are_reported_not_fatal(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "bad.json").write_text("{not json")
            (d / "invalid.json").write_text(json.dumps({"task_id": "x"}))
            runs, problems = score.load_runs(d)
            self.assertEqual(runs, [])
            self.assertEqual(len(problems), 2 + len(score.validate({"task_id": "x"})) - 1)

    def test_shipped_example_is_valid_and_marked_synthetic(self):
        data = json.loads((ROOT / "eval-framework" / "run-record.example.json").read_text())
        self.assertTrue(data["example"])
        self.assertEqual(score.validate(data), [])

    def test_markdown_report_and_empty_condition_message(self):
        runs = [rec(cond="baseline"), rec(cond="profile", run=2)]
        md = score.render_md(score.compare(runs), [])
        self.assertIn("Quality score", md)
        self.assertIn("Small samples are anecdotes", md)
        only = score.render_md(score.compare([rec()]), [])
        self.assertIn("Both conditions need at least one run", only)

    def test_cli_runs_on_empty_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(score.main([tmp]), 0)
            self.assertEqual(score.main([str(Path(tmp) / "missing")]), 3)


if __name__ == "__main__":
    unittest.main()
