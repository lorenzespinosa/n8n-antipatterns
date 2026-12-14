import runpy
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'find-pattern.py'
matches = runpy.run_path(str(SCRIPT))['matches']


def search(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], cwd=ROOT / 'tests',
        text=True, capture_output=True,
    )


def expected_hit(filename, entry_id):
    path = ROOT / 'catalog' / filename
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if line.startswith(f'### {entry_id}: '):
            return f'catalog/{filename}:{number}: {line}\n'
    raise AssertionError(f'Missing {entry_id} in {filename}')


class FindPatternTests(unittest.TestCase):
    def test_symptom_points_to_exact_heading_from_another_directory(self):
        result = search('Duplicate Records')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected_hit('error-handling.md', 'ERR-4'))

    def test_show_fix_reads_the_matching_entry_only(self):
        result = search('--show-fix', 'duplicate records')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('Fix: Derive the idempotency key', result.stdout)
        self.assertNotIn('Sources:', result.stdout)
        self.assertEqual(result.stdout.count('Fix: '), 1)

    def test_every_entry_has_a_fix(self):
        result = search('--show-fix', 'symptom:')
        self.assertEqual(result.returncode, 0, result.stderr)
        count = sum(line.startswith('### ') for path in (ROOT / 'catalog').glob('*.md')
                    for line in path.read_text(encoding='utf-8').splitlines())
        self.assertGreater(count, 0)
        self.assertEqual(result.stdout.count('Fix: '), count)

    def test_no_match_leaves_stdout_empty(self):
        result = search('missing-example-xyz')
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, '')
        self.assertIn('No matches', result.stderr)

    def test_blank_query_is_a_usage_error(self):
        result = search('  ')
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertIn('usage:', result.stderr)

    def test_id_selects_only_the_named_entry(self):
        text = ('### DEMO-10: Also see DEMO-1\n'
                '### DEMO-1: First example\n'
                '### DEMO-2: Another example\nSee DEMO-1.')
        self.assertEqual(list(matches(text, 'demo-1')), [(2, '### DEMO-1: First example')])

    def test_wrapped_phrase_ignores_sources_and_unrelated_sections(self):
        text = ('# Delayed output\n'
                '### DEMO-1: Slow step\n**Symptom:** Delayed\n  output\n'
                '### DEMO-2: Next step\n**Sources:**\n- Delayed output\n'
                '### DEMO-3: Final step\n## Notes\nDelayed output')
        self.assertEqual(list(matches(text, 'delayed output')), [(2, '### DEMO-1: Slow step')])

    def test_multiword_query_returns_each_matching_entry_once(self):
        result = search('queue', 'mode')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            expected_hit('performance-and-memory.md', 'PERF-3')
            + expected_hit('performance-and-memory.md', 'PERF-4'),
        )

    def test_pasted_phrase_with_inline_code(self):
        result = search('returned 200 with `success: false`')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected_hit('error-handling.md', 'ERR-2'))
