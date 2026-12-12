"""Tests for scripts/verify.py. Run: python -m unittest discover -s tests -v"""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify  # noqa: E402


def make_project(files: dict[str, str]) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="bp-test-"))
    for rel, content in files.items():
        p = tmp / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
    return tmp


def scan(files, mode="existing", config=None):
    root = make_project(files)
    return verify.Scanner(root, mode, config or {}).run()


def rules(findings, rule=None, severity=None):
    return [f for f in findings if (rule is None or f.rule == rule) and (severity is None or f.severity == severity)]


class RandomDataTests(unittest.TestCase):
    def test_random_in_metric_store_is_error(self):
        f = scan({"frontend/src/stores/dataStore.ts": "const healthScore = Math.random() * 100;\n"})
        self.assertEqual(len(rules(f, "random-data", "error")), 1)

    def test_random_for_ids_is_info(self):
        f = scan({"frontend/src/components/Toast.tsx": "const id = Math.random().toString(36).slice(2);\n"})
        self.assertEqual(len(rules(f, "random-data", "info")), 1)
        self.assertEqual(len(rules(f, "random-data", "error")), 0)

    def test_random_for_animation_is_info(self):
        f = scan({"frontend/src/components/Particles.tsx": "const particleOffset = Math.random() * 20;\n"})
        self.assertEqual(len(rules(f, "random-data", "info")), 1)

    def test_random_in_tests_and_seed_files_is_ignored(self):
        f = scan({"frontend/src/stores/dataStore.test.ts": "const healthScore = Math.random();\n",
                  "backend/app/seed.py": "import random\nrevenue = random.randint(1, 9)\n"})
        self.assertEqual(rules(f, "random-data"), [])

    def test_python_random_in_service_with_metric_name_is_error(self):
        f = scan({"backend/app/services/metrics.py": "import random\nforecast_accuracy = random.uniform(0.7, 0.9)\n"})
        self.assertEqual(len(rules(f, "random-data", "error")), 1)

    def test_suppression_with_reason_hides_finding(self):
        src = "// builder-profile: allow random-data -- demo ticker in the landing mock-up\nconst healthScore = Math.random() * 100;\n"
        f = scan({"frontend/src/stores/dataStore.ts": src})
        self.assertEqual(rules(f, "random-data"), [])
        self.assertEqual(rules(f, "suppression-needs-reason"), [])

    def test_suppression_without_reason_is_reported_and_does_not_suppress(self):
        src = "// builder-profile: allow random-data\nconst healthScore = Math.random() * 100;\n"
        f = scan({"frontend/src/stores/dataStore.ts": src})
        self.assertEqual(len(rules(f, "random-data", "error")), 1)
        self.assertEqual(len(rules(f, "suppression-needs-reason")), 1)

    def test_severity_override_from_config(self):
        f = scan({"frontend/src/stores/dataStore.ts": "const healthScore = Math.random();\n"},
                 config={"severity_overrides": {"random-data": "warn"}})
        self.assertEqual(len(rules(f, "random-data", "warn")), 1)


class PlaceholderAndLocalhostTests(unittest.TestCase):
    def test_lorem_ipsum_warns_but_not_in_docs_or_tests(self):
        f = scan({"frontend/src/pages/Home.tsx": "<p>Lorem ipsum dolor</p>\n",
                  "docs/readme.md": "lorem ipsum\n",
                  "frontend/src/pages/Home.test.tsx": "const t = 'lorem ipsum';\n"})
        warns = rules(f, "placeholder-content", "warn")
        self.assertEqual([w.path for w in warns], ["frontend/src/pages/Home.tsx"])

    def test_todo_near_complete_status_warns(self):
        src = "def make_report():\n    # TODO: actually generate the file in Celery\n    return {'status': 'completed'}\n"
        f = scan({"backend/app/routers/reports.py": src})
        self.assertEqual(len(rules(f, "placeholder-content", "warn")), 1)

    def test_plain_todo_is_info(self):
        f = scan({"backend/app/services/x.py": "# TODO: tidy this\nx = 1\n"})
        self.assertEqual(len(rules(f, "placeholder-content", "info")), 1)
        self.assertEqual(rules(f, "placeholder-content", "warn"), [])

    def test_localhost_in_network_call_warns(self):
        f = scan({"frontend/src/stores/dataStore.ts": "await fetch('http://localhost:5000/send', {method: 'POST'});\n"})
        self.assertEqual(len(rules(f, "hardcoded-localhost", "warn")), 1)

    def test_localhost_in_config_env_and_tests_is_ignored(self):
        f = scan({"frontend/vite.config.ts": "proxy: 'http://localhost:8000'\n",
                  "frontend/src/api.ts": "const base = import.meta.env.VITE_API || 'http://localhost:8000';\n",
                  "backend/tests/test_api.py": "URL = 'http://localhost:8000'\n"})
        self.assertEqual(rules(f, "hardcoded-localhost"), [])


class ColorTests(unittest.TestCase):
    TOKENS = ":root{--canvas:#F4F3EE;--surface:#F8F7F3;--accent:#D9653F;--ink:#111111;}\n"

    def test_off_token_hex_flagged_when_many(self):
        comp = "const a = {color:'#123456', background:'#654321', border:'1px solid #abcdef'};\n"
        f = scan({"src/styles/theme.css": self.TOKENS, "src/components/Card.tsx": comp})
        self.assertEqual(len(rules(f, "off-token-color", "warn")), 1)

    def test_token_hex_and_allowlist_are_fine(self):
        comp = "const a = {color:'#D9653F', background:'#fff', border:'1px solid #111111'};\n"
        f = scan({"src/styles/theme.css": self.TOKENS, "src/components/Card.tsx": comp})
        self.assertEqual(rules(f, "off-token-color"), [])

    def test_single_off_token_color_is_info_only(self):
        comp = "const a = {fill:'#123456'};\n"
        f = scan({"src/styles/theme.css": self.TOKENS, "src/components/Chart.tsx": comp})
        self.assertEqual(len(rules(f, "off-token-color", "info")), 1)
        self.assertEqual(rules(f, "off-token-color", "warn"), [])

    def test_no_tokens_means_no_color_findings(self):
        f = scan({"src/components/Card.tsx": "const a = {color:'#123456', background:'#654321', border:'#abcdef'};\n"})
        self.assertEqual(rules(f, "off-token-color"), [])

    def test_anchor_ids_are_not_colors(self):
        comp = "<a href=\"#fade\">x</a>\n<div style={{color:'#D9653F'}}/>\n"
        f = scan({"src/styles/theme.css": self.TOKENS, "src/components/Nav.tsx": comp})
        self.assertEqual(rules(f, "off-token-color"), [])


class StructureTests(unittest.TestCase):
    def test_file_size_is_signal_never_error(self):
        big = "\n".join(f"export const a{i} = {i};" for i in range(1200)) + "\n"
        f = scan({"src/big.ts": big})
        sizes = rules(f, "file-size")
        self.assertEqual(len(sizes), 1)
        self.assertEqual(sizes[0].severity, "warn")
        self.assertEqual(rules(f, severity="error"), [])

    def test_medium_file_is_info(self):
        medium = "\n".join(f"x{i} = {i}" for i in range(600)) + "\n"
        f = scan({"app/mid.py": medium})
        self.assertEqual(rules(f, "file-size")[0].severity, "info")

    def test_create_all_without_migrations_warns(self):
        f = scan({"backend/app/database.py": "Base.metadata.create_all(bind=engine)\n"})
        self.assertEqual(len(rules(f, "missing-migrations", "warn")), 1)

    def test_create_all_mentioned_in_a_string_is_not_a_call(self):
        f = scan({"tools/check.py": "if 'create_all(' in line:\n    pass\n"})
        self.assertEqual(rules(f, "missing-migrations"), [])

    def test_create_all_with_migrations_is_info(self):
        f = scan({"backend/app/database.py": "Base.metadata.create_all(bind=engine)\n",
                  "database/migrations/versions/001_init.py": "revision = '001'\n"})
        self.assertEqual(len(rules(f, "missing-migrations", "info")), 1)

    def test_ts_not_strict_depends_on_mode(self):
        files = {"frontend/tsconfig.app.json": '{"compilerOptions": {"noUnusedLocals": true}}'}
        self.assertEqual(rules(scan(files, "existing"), "ts-not-strict")[0].severity, "info")
        self.assertEqual(rules(scan(files, "new"), "ts-not-strict")[0].severity, "warn")

    def test_ts_strict_passes(self):
        f = scan({"frontend/tsconfig.app.json": '{"compilerOptions": {"strict": true}}'}, "new")
        self.assertEqual(rules(f, "ts-not-strict"), [])

    def test_limit_drift_detects_ui_vs_server_mismatch(self):
        f = scan({"backend/app/core/config.py": "MAX_UPLOAD_SIZE_MB: int = 50\n",
                  "frontend/src/pages/Overview.tsx": "<p>Supports CSV up to 100 MB</p>\n"})
        self.assertEqual(len(rules(f, "limit-drift", "warn")), 1)

    def test_limit_drift_handles_byte_expressions_and_matches(self):
        f = scan({"backend/app/core/config.py": "MAX_FILE_SIZE = 50 * 1024 * 1024\n",
                  "frontend/src/pages/Overview.tsx": "<p>Upload files up to 50 MB</p>\n"})
        self.assertEqual(rules(f, "limit-drift"), [])

    def test_unpinned_python_depends_on_mode(self):
        files = {"backend/requirements.txt": "fastapi>=0.110\nuvicorn==0.30.0\n"}
        self.assertEqual(rules(scan(files, "existing"), "unpinned-python")[0].severity, "info")
        self.assertEqual(rules(scan(files, "new"), "unpinned-python")[0].severity, "warn")

    def test_lock_file_silences_unpinned(self):
        f = scan({"backend/requirements.txt": "fastapi>=0.110\n", "backend/uv.lock": "x"}, "new")
        self.assertEqual(rules(f, "unpinned-python"), [])


class MlTests(unittest.TestCase):
    def test_fit_before_split_in_same_function(self):
        src = ("from sklearn.preprocessing import StandardScaler\n"
               "from sklearn.model_selection import train_test_split\n"
               "def train(df):\n"
               "    scaler = StandardScaler()\n"
               "    X = scaler.fit_transform(df)\n"
               "    X_train, X_test = train_test_split(X)\n")
        f = scan({"ml/train.py": src})
        self.assertEqual(len(rules(f, "ml-fit-before-split", "warn")), 1)

    def test_fit_after_split_is_fine(self):
        src = ("from sklearn.preprocessing import StandardScaler\n"
               "from sklearn.model_selection import train_test_split\n"
               "def train(df):\n"
               "    X_train, X_test = train_test_split(df)\n"
               "    scaler = StandardScaler()\n"
               "    scaler.fit(X_train)\n")
        self.assertEqual(rules(scan({"ml/train.py": src}), "ml-fit-before-split"), [])

    def test_fit_in_other_function_is_not_flagged(self):
        src = ("from sklearn.preprocessing import StandardScaler\n"
               "def prep(df):\n"
               "    scaler = StandardScaler()\n"
               "    return scaler.fit_transform(df)\n"
               "def split(df):\n"
               "    from sklearn.model_selection import train_test_split\n"
               "    return train_test_split(df)\n")
        self.assertEqual(rules(scan({"ml/train.py": src}), "ml-fit-before-split"), [])

    def test_cv_on_processed_data_warns(self):
        src = ("from sklearn.model_selection import cross_val_score\n"
               "scores = cross_val_score(model, X_train_processed, y_train, cv=5)\n")
        self.assertEqual(len(rules(scan({"ml/tune.py": src}), "ml-cv-on-processed", "warn")), 1)

    def test_cv_on_pipeline_is_fine(self):
        src = ("from sklearn.model_selection import cross_val_score\n"
               "scores = cross_val_score(pipeline, X_train, y_train, cv=5)\n")
        self.assertEqual(rules(scan({"ml/tune.py": src}), "ml-cv-on-processed"), [])

    def test_provenance_info_unless_documented(self):
        src = "import sklearn\n"
        self.assertEqual(len(rules(scan({"ml/m.py": src}), "ml-no-provenance")), 1)
        self.assertEqual(rules(scan({"ml/m.py": src, "docs/DATA_CARD.md": "source: x"}), "ml-no-provenance"), [])


class ReportLintTests(unittest.TestCase):
    GOOD = ("## Changed\n- `Button.tsx` label updated\n## Evidence\n- ran `npm test`: 12 passed\n"
            "- screenshots at 375, 768 and 1280 px, no horizontal scroll\n## Not verified\n- Safari rendering\n## Risks\n- none known\n")

    def test_good_report_passes(self):
        self.assertEqual(verify.lint_report(self.GOOD, "M", ui=True), [])

    def test_missing_not_verified_is_error(self):
        text = self.GOOD.replace("## Not verified\n- Safari rendering\n", "")
        errs = [f for f in verify.lint_report(text, "M") if f.severity == "error"]
        self.assertTrue(any("not verified" in f.message for f in errs))

    def test_evidence_without_proof_is_error(self):
        text = "## Changed\nstuff\n## Evidence\nEverything looks good.\n## Not verified\nnothing\n## Risks\nnone\n"
        findings = verify.lint_report(text, "M")
        self.assertTrue(any(f.rule == "report-evidence" and f.severity == "error" for f in findings))

    def test_vague_phrases_warn(self):
        text = self.GOOD.replace("12 passed", "12 passed, should work on Safari")
        self.assertTrue(any(f.rule == "report-evidence" and f.severity == "warn" for f in verify.lint_report(text, "M")))

    def test_small_task_needs_no_risks_section(self):
        text = "## Changed\nlabel\n## Evidence\n`npm test` passed\n## Not verified\nnothing else\n"
        self.assertEqual(verify.lint_report(text, "S"), [])
        self.assertTrue(any("risks" in f.message for f in verify.lint_report(text, "M")))

    def test_ui_requires_three_widths(self):
        text = self.GOOD.replace("375, 768 and 1280 px", "desktop only")
        self.assertTrue(any(f.rule == "report-responsive" for f in verify.lint_report(text, "M", ui=True)))

    def test_sentence_starting_with_changed_is_not_a_heading(self):
        text = "## Changed\nChanged the label.\n## Evidence\n`pytest` passed\n## Not verified\nnothing\n## Risks\nnone\n"
        self.assertEqual(verify.lint_report(text, "M"), [])

    def test_bold_and_plain_headings_work(self):
        text = "**Changed**\nx\n**Evidence**\n`ls` output\nNot verified:\nmobile\nRisks\nnone\n"
        self.assertEqual(verify.lint_report(text, "M"), [])


class CliTests(unittest.TestCase):
    def run_cli(self, argv):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = verify.main(argv)
        return code, buf.getvalue()

    def test_exit_codes(self):
        bad = make_project({"frontend/src/stores/s.ts": "const healthScore = Math.random();\n"})
        warn = make_project({"backend/app/database.py": "Base.metadata.create_all(bind=engine)\n"})
        clean = make_project({"src/a.ts": "export const a = 1;\n"})
        self.assertEqual(self.run_cli(["scan", str(bad)])[0], 1)
        self.assertEqual(self.run_cli(["scan", str(warn)])[0], 0)
        self.assertEqual(self.run_cli(["scan", str(warn), "--strict"])[0], 2)
        self.assertEqual(self.run_cli(["scan", str(clean), "--strict"])[0], 0)
        self.assertEqual(self.run_cli(["scan", str(clean / "missing")])[0], 3)

    def test_json_output_and_config_file(self):
        root = make_project({"frontend/src/stores/s.ts": "const healthScore = Math.random();\n",
                             ".builder-profile.json": json.dumps({"severity_overrides": {"random-data": "info"}, "mode": "new"})})
        code, out = self.run_cli(["scan", str(root), "--format", "json"])
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["counts"]["error"], 0)
        self.assertIn("mode=new", data["header"])

    def test_ignore_globs(self):
        root = make_project({"legacy/old.ts": "const healthScore = Math.random();\n",
                             ".builder-profile.json": json.dumps({"ignore": ["legacy/*"]})})
        self.assertEqual(self.run_cli(["scan", str(root)])[0], 0)

    def test_scanner_is_read_only(self):
        root = make_project({"src/a.ts": "const healthScore = Math.random();\n"})
        before = sorted((p.name, p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file())
        self.run_cli(["scan", str(root)])
        after = sorted((p.name, p.stat().st_mtime_ns) for p in root.rglob("*") if p.is_file())
        self.assertEqual(before, after)

    def test_report_command(self):
        rep = make_project({"r.md": ReportLintTests.GOOD}) / "r.md"
        self.assertEqual(self.run_cli(["report", str(rep), "--size", "M", "--ui"])[0], 0)
        bad = make_project({"r.md": "## Changed\nx\n"}) / "r.md"
        self.assertEqual(self.run_cli(["report", str(bad)])[0], 1)


if __name__ == "__main__":
    unittest.main()
