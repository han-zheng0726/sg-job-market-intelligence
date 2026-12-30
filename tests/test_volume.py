import unittest

import pandas as pd

from volume import ROOT, PME, build, totals


class VolumeTests(unittest.TestCase):
    def setUp(self):
        self.raw = pd.read_csv(ROOT / "data/counts.csv")

    def test_two_quarters(self):
        table = build()
        self.assertEqual(table["vacancies_2026-Q2"].tolist(), [6200,4500,4400,4000,1900,600])
        self.assertEqual(table["vacancies_change"].tolist(), [400,-1000,-800,-1200,-600,-100])

    def test_ignore_overlapping_breakdown(self):
        expected = totals(self.raw)
        self.raw.loc[self.raw.occupation.str.endswith("technicians"), "job_vacancy"] = "99999"
        pd.testing.assert_frame_equal(totals(self.raw), expected)

    def test_incomplete_pair_fails(self):
        with self.assertRaises(ValueError):
            totals(self.raw[self.raw.occupation != PME])
