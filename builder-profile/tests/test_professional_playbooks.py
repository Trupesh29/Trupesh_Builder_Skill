"""Structural checks, not tests of agent reasoning."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / 'references'

class ProfessionalPlaybookTests(unittest.TestCase):
    def test_map_routes_to_every_playbook(self):
        text = (REF / 'professional-map.md').read_text(encoding='utf-8')
        links = set(re.findall(r'\]\(professional/([a-z-]+\.md)\)', text))
        files = {p.name for p in (REF / 'professional').glob('*.md')}
        self.assertEqual(links, files)
        self.assertEqual(len(files), 15)

    def test_modules_are_compact_and_have_triggers(self):
        for path in (REF / 'professional').glob('*.md'):
            with self.subTest(path=path.name):
                text = path.read_text(encoding='utf-8')
                self.assertIn('**Load when:**', text)
                self.assertLess(len(text.split()), 500)

    def test_core_has_selective_map_and_preserves_review(self):
        core = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        for marker in ('references/professional-map.md', 'Prior approval', 'S normally needs no references', 'one critical pass', 'Not verified', 'Never bypass permissions'):
            self.assertIn(marker, core)
