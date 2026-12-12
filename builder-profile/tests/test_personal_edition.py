import re
import unittest
from pathlib import Path
from test_verify import scan, rules

ROOT = Path(__file__).resolve().parent.parent

class PersonalEditionTests(unittest.TestCase):
    def test_personal_map_routes_all_six(self):
        p = ROOT/'references/personal-preferences.md'
        files = {f.name for f in (p.parent/'personal').glob('*.md')}
        self.assertEqual(files, set(re.findall(r'\]\(personal/([a-z-]+\.md)\)', p.read_text(encoding='utf-8'))))
        self.assertEqual(len(files), 6)
    def test_mixed_css_not_exempt(self):
        f = scan({'src/mixed.css': ':root{--a:#112233;--b:#223344;--c:#334455}.card{color:#987654;background:#456789;border:1px solid #abcdef}'})
        self.assertEqual(len(rules(f,'off-token-color','warn')),1)
    def test_nested_theme_and_allowed_colors(self):
        f = scan({'src/theme.css': '@media (prefers-color-scheme: dark){:root{--surface:#123456}} [data-theme="light"]{--ink:#456789} .card{color:#456789;background:#123456;border-color:#fff}'})
        self.assertEqual(rules(f,'off-token-color'),[])
    def test_css_suppression(self):
        f = scan({'src/theme.css': ':root{--a:#112233}\n/* builder-profile: allow off-token-color -- approved illustration */\n.x{fill:#987654}'})
        self.assertEqual(rules(f,'off-token-color'),[])
    def test_compressed_source_not_exempt(self):
        f = scan({'src/page.tsx': 'export const a = [' + '1,'*900 + '0];', 'src/page.css': '.x{'+'padding:0;'*150+'}', 'dist/vendor.min.css': 'x'*2000})
        hits = rules(f,'file-size')
        self.assertEqual({x.path for x in hits},{'src/page.tsx','src/page.css'})
        self.assertTrue(all(x.severity=='info' for x in hits))
    def test_core_has_acceptance_and_readiness(self):
        s=(ROOT/'SKILL.md').read_text(encoding='utf-8')
        for word in ['observable acceptance checks','risky prerequisites','vertical slice','reverify','personal-preferences.md']:
            self.assertIn(word,s)

    def test_legacy_install_replaced_with_backup(self):
        import tempfile
        import install
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            legacy = home/'.codex/skills/builder-profile'
            legacy.mkdir(parents=True)
            (legacy/'old-marker').write_text('old')
            self.assertEqual(install.main(['--target','codex-user','--force','--skip-validate'], home=home),0)
            self.assertTrue((legacy/'SKILL.md').exists())
            self.assertFalse((home/'.agents/skills/builder-profile').exists())
            self.assertTrue(any((home/'builder-profile-backups').glob('*/old-marker')))

    def test_duplicate_active_install_refuses(self):
        import tempfile
        import install
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            for d in ('.codex','.agents'):
                (home/d/'skills/builder-profile').mkdir(parents=True)
            self.assertEqual(install.main(['--target','codex-user','--force','--skip-validate'],home=home),1)
