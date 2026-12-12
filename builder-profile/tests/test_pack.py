"""Structural tests for the skill pack itself. Run: python -m unittest discover -s tests -v"""
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import budget  # noqa: E402
import build_adapters  # noqa: E402
import install  # noqa: E402

WORD_LIMITS = {"findings-register.md": 1300, "working-agreement.md": 800}
DEFAULT_WORD_LIMIT = 700


def frontmatter(text: str) -> dict:
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    assert m, "SKILL.md must start with frontmatter"
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


class SkillFileTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.fm = frontmatter(self.text)

    def test_frontmatter_is_valid(self):
        self.assertEqual(set(self.fm), {"name", "description"})
        self.assertRegex(self.fm["name"], r"^[a-z0-9-]+$")
        self.assertEqual(self.fm["name"], ROOT.name if ROOT.name == "builder-profile" else "builder-profile")
        self.assertLessEqual(len(self.fm["description"]), 1024)
        self.assertNotRegex(self.fm["description"], r"[<>]")

    def test_description_states_when_to_use(self):
        self.assertIn("Use for", self.fm["description"])

    def test_core_is_under_token_budget(self):
        self.assertLess(budget.estimate_tokens(self.text), 800)

    def test_every_reference_is_linked_and_exists(self):
        linked = set(re.findall(r"`references/([\w-]+\.md)`", self.text))
        actual = {p.name for p in (ROOT / "references").glob("*.md")}
        self.assertEqual(linked, actual, "SKILL.md must link every reference, and only existing ones")

    def test_script_paths_mentioned_exist(self):
        for rel in re.findall(r"`python (scripts/[\w./-]+\.py)", self.text):
            self.assertTrue((ROOT / rel).is_file(), rel)

    def test_references_stay_small(self):
        for p in (ROOT / "references").glob("*.md"):
            words = len(p.read_text(encoding="utf-8").split())
            self.assertLess(words, WORD_LIMITS.get(p.name, DEFAULT_WORD_LIMIT), f"{p.name} has {words} words")


class ReferenceContentTests(unittest.TestCase):
    def setUp(self):
        self.reg = (ROOT / "references" / "findings-register.md").read_text(encoding="utf-8")

    def test_register_separates_verified_and_unverified(self):
        for marker in ("## V:", "## O:", "## U:"):
            self.assertIn(marker, self.reg)

    def test_every_unverified_item_has_a_verification_step(self):
        rows = [ln for ln in self.reg.splitlines() if re.match(r"\| U\d+ ", ln)]
        self.assertGreaterEqual(len(rows), 20)
        for row in rows:
            cells = [c.strip() for c in row.strip("|").split("|")]
            self.assertEqual(len(cells), 3, row)
            self.assertTrue(cells[2], f"missing verification step: {row}")

    def test_anti_pattern_ids_exist_in_register(self):
        anti = (ROOT / "references" / "anti-patterns.md").read_text(encoding="utf-8")
        used = set(re.findall(r"\b([VOU]\d+)\b", anti))
        self.assertTrue(used)
        known = set(re.findall(r"\| ([VOU]\d+) \|", self.reg))
        self.assertTrue(used <= known, f"unknown ids: {used - known}")

    def test_user_failure_cases_are_preserved_as_rules(self):
        anti = (ROOT / "references" / "anti-patterns.md").read_text(encoding="utf-8")
        for v in ("V1", "V2", "V3", "V4", "V5", "V6", "V8", "V9"):
            self.assertIn(v, anti, f"{v} has no preventive rule")

    def test_refinements_are_recorded(self):
        dec = (ROOT / "references" / "project-decisions.md").read_text(encoding="utf-8")
        for r in ("R1", "R2", "R3", "R4", "R5", "R6"):
            self.assertIn(r, dec)
        for d in ("D1", "D8"):
            self.assertIn(d, dec)

    def test_no_hardcoded_black_selection_rule(self):
        design = (ROOT / "references" / "design-principles.md").read_text(encoding="utf-8")
        self.assertIn("--selected-bg", design)
        self.assertNotRegex(design.lower(), r"black means selected")


class AdapterAndInstallTests(unittest.TestCase):
    def test_adapters_in_sync_with_skill_md(self):
        self.assertEqual(build_adapters.main(["--check"]), 0, "run: python scripts/build_adapters.py")

    def test_agents_adapter_rewrites_paths(self):
        text = (ROOT / "adapters" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn(".builder-profile/references/working-agreement.md", text)
        self.assertNotIn("`references/", text)

    @unittest.skipIf(os.environ.get("BP_VALIDATING"), "already running inside an install validation")
    def test_install_to_temp_and_validate(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp) / "home"
            code = install.main(["--target", "claude-user", "--skip-validate"], home=home)
            self.assertEqual(code, 0)
            dest = home / ".claude" / "skills" / "builder-profile"
            self.assertTrue((dest / "SKILL.md").is_file())
            self.assertEqual(install.validate(dest), [])

    def test_install_refuses_overwrite_without_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            self.assertEqual(install.main(["--target", "codex-user", "--skip-validate"], home=home), 0)
            self.assertEqual(install.main(["--target", "codex-user", "--skip-validate"], home=home), 1)
            self.assertEqual(install.main(["--target", "codex-user", "--skip-validate", "--force"], home=home), 0)

    def test_project_and_other_targets_resolve(self):
        home = Path("/h")
        self.assertEqual(install.destination("claude-project", "/p", None, home), Path("/p/.claude/skills/builder-profile"))
        self.assertEqual(install.destination("codex-project", "/p", None, home), Path("/p/.agents/skills/builder-profile"))
        self.assertEqual(install.destination("antigravity-project", "/p", None, home), Path("/p/.agent/skills/builder-profile"))
        self.assertEqual(install.destination("antigravity-user", None, None, home), Path("/h/.gemini/antigravity/skills/builder-profile"))

    def test_dry_run_copies_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(install.main(["--target", "path", "--dest", tmp, "--dry-run"]), 0)
            self.assertFalse((Path(tmp) / "builder-profile").exists())


@unittest.skipUnless((ROOT / "evals").is_dir(), "evals/ is not part of packaged .skill files")
class EvalCaseTests(unittest.TestCase):
    def test_cases_follow_skill_creator_layout(self):
        cases = [p for p in (ROOT / "evals").iterdir() if p.is_dir()]
        self.assertGreaterEqual(len(cases), 3)
        for case in cases:
            self.assertRegex(case.name, r"^[a-z][a-z0-9-]*$")
            self.assertTrue((case / "prompt.md").is_file(), case.name)
            yaml = (case / "case.yaml").read_text(encoding="utf-8")
            self.assertIn('schema_version: "1.1"', yaml)
            self.assertIn(f"name: {case.name}", yaml)
            graders = sorted((case / "graders").glob("*.md"))
            self.assertTrue(graders, case.name)
            for g in graders:
                self.assertRegex(g.name, r"^\d\d-[a-z0-9-]+\.md$")
                self.assertTrue(g.read_text(encoding="utf-8").startswith("---\ntype: llm\nfocus: trace\nweight: 1\n---"))

    def test_input_files_listed_in_prompt(self):
        for case in (ROOT / "evals").iterdir():
            if (case / "files").is_dir():
                prompt = (case / "prompt.md").read_text(encoding="utf-8")
                self.assertRegex(prompt, r"Input files: ")
                self.assertTrue((case / "place-files.sh").is_file())


if __name__ == "__main__":
    unittest.main()
