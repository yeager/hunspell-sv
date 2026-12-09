"""The build must never promote words solely from translation frequency."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CuratedBuildTests(unittest.TestCase):
    def test_normalizes_curated_entries_without_inventing_words(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / 'base.dic'
            output = Path(folder) / 'out.dic'
            base.write_text('99\nUbuntu/XY\nord/AB\nord/AB', encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'build.py'), '--base', str(base),
                            '--output', str(output)], check=True, capture_output=True)
            self.assertEqual(output.read_text(encoding='utf-8'), '2\nUbuntu/XY\nord/AB\n')

    def test_rejects_tm_frequency_as_dictionary_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / 'out.dic'
            output.write_text('keep me', encoding='utf-8')
            result = subprocess.run([sys.executable, str(ROOT / 'build.py'),
                                     '--output', str(output), '--tm-db', str(Path(folder) / 'tm.db')],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('individually verified', result.stderr)
            self.assertEqual(output.read_text(encoding='utf-8'), 'keep me')


if __name__ == '__main__':
    unittest.main()
