"""Paradigm checks for the December translation review."""
from pathlib import Path
import shutil
import unittest

import build

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
class ReviewedCompounds(unittest.TestCase):
    def test_swedish_forms(self):
        accepted = set((ROOT / 'tests' / 'reviewed-forms-20261216.txt').read_text(encoding='utf-8').splitlines())
        self.assertEqual(len(accepted), 1125)
        rejected = {'övervakningsvyar', 'sändbufferter', 'loggfilskatalogar', 'applåss', 'utgångsfaserer', 'laddningsgränss', 'molnanslutninger'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted | rejected, ROOT / name), rejected)


    def test_librepcb_via_and_tessellation_terms(self):
        accepted = set((ROOT / 'tests' / 'reviewed-forms-20261223-librepcb.txt').read_text(encoding='utf-8').splitlines())
        self.assertEqual(len(accepted), 15)
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted, ROOT / name), set())

    def test_compound_boundaries(self):
        accepted = {'fjärresurs', 'fjärresursen', 'fjärresurser', 'fjärresurserna',
                    'dörregel', 'dörregeln', 'dörreglar', 'dörreglarnas'}
        endings = ('', 's', 'en', 'ens', 'ar', 'ars', 'arna', 'arnas')
        accepted.update('snabblänk' + ending for ending in endings)
        rejected = {'fjärrresurs', 'fjärrresursen', 'fjärrresurser', 'fjärrresurserna',
                    'dörrregel', 'dörrregeln', 'dörrreglar', 'dörrreglarnas', 'tilllåta'}
        rejected.update('snabbblänk' + ending for ending in endings)
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted | rejected, ROOT / name), rejected)

    def test_december_17_inflections(self):
        forms = (ROOT / 'tests/reviewed-forms-20261217.txt').read_text(encoding='utf-8')
        accepted = set(forms.splitlines())
        self.assertEqual(len(accepted), 682)
        self.assertNotRegex(forms, r'(.)\1\1')
        rejected = {'spektrogramet', 'skivningsprogramet', 'makrokommandoer',
                    'standardfelströmar', 'sidkartar', 'brusgrinder', 'spårvyar',
                    'avklingningsfaktorar', 'makrofilller', 'makrofilar', 'makrofilarna'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted | rejected, ROOT / name), rejected)


@unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
class KdeReviewedCompounds(unittest.TestCase):
    def test_kde_compounds(self):
        forms = set((ROOT / 'tests/reviewed-forms-20261229-kde.txt').read_text(encoding='utf-8').splitlines())
        self.assertEqual(len(forms), 27)
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(forms, ROOT / name), set())
