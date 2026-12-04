"""Check Jev skill candidates and session binding."""
import os
from pathlib import Path
import runpy
import unittest

JEV = runpy.run_path(str(Path(__file__).resolve().parents[3] / 'scripts/jev-workflow'), run_name='imported')
SESSION_VARIABLES = ('CLAUDE_CODE_SESSION_ID', 'CLAUDE_SESSION_ID', 'CODEX_SESSION_ID')


class CatalogTests(unittest.TestCase):
    def test_all_catalog_skills_are_recommendable_in_every_mode(self):
        for mode in ('direct', 'firstmate'):
            names = JEV['catalog'](mode)
            for skill in ('gh-axi', 'gkdev-branch', 'typesafe-ai', 'code-review',
                          'render-output', 'jev-workflow', 'grill-me', 'grilling',
                          'implement-spec', 'chief-of-staff', 'claude-handoff'):
                self.assertIn(skill, names, (mode, skill))
            self.assertTrue(names['grill-me']['user_invoked'])


    def test_every_candidate_has_a_skill_file(self):
        root = Path(__file__).resolve().parents[2] / 'skills'
        for name in JEV['catalog']('direct'):
            self.assertTrue((root / name / 'SKILL.md').exists(), name)


class SessionTests(unittest.TestCase):
    def setUp(self):
        saved = {name: os.environ.pop(name, None) for name in SESSION_VARIABLES}
        self.addCleanup(lambda: os.environ.update({k: v for k, v in saved.items() if v is not None}))

    def test_claude_code_session_variable_binds_a_claude_session(self):
        os.environ['CLAUDE_CODE_SESSION_ID'] = 'abc'
        self.assertEqual(JEV['current_session'](), ('claude', 'abc'))

    def test_codex_wins_and_no_variable_means_unbound(self):
        os.environ['CLAUDE_CODE_SESSION_ID'] = 'abc'
        os.environ['CODEX_SESSION_ID'] = 'xyz'
        self.assertEqual(JEV['current_session'](), ('codex', 'xyz'))
        del os.environ['CODEX_SESSION_ID'], os.environ['CLAUDE_CODE_SESSION_ID']
        self.assertEqual(JEV['current_session'](), ('unknown', None))


unittest.main()
