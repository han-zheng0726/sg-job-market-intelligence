import unittest
import pandas as pd
from trends import panel, ROOT, SECTORS, summarize
from volume import build


class TrendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counts = pd.read_csv(ROOT/"data/counts.csv")
        cls.rates = pd.read_csv(ROOT/"data/vacancies.csv")
        cls.data = panel(cls.counts, cls.rates)

    def test_original_comparison(self):
        original = build()
        self.assertEqual(len(self.data), 246)
        for quarter in ["2025-Q2", "2026-Q2"]:
            d = self.data.xs(quarter, level="quarter").loc[original.index]
            self.assertEqual(d.total.tolist(), original["vacancies_"+quarter].tolist())
            self.assertEqual(d.rate_pct.tolist(), original["rate_"+quarter].tolist())

    def test_windows_reset_per_industry(self):
        for sector in SECTORS:
            d = self.data.loc[sector]
            self.assertEqual(d.total_ma4.isna().sum(), 3)
            self.assertEqual(d.total_ma4.iloc[3], sum(d.total.iloc[:4])/4)
            self.assertTrue(d.total_yoy_pct.iloc[:4].isna().all())
            self.assertAlmostEqual(d.total_yoy_pct.iloc[4], 100*(d.total.iloc[4]/d.total.iloc[0]-1))

    def test_it(self):
        row = summarize(self.data).loc["it and other information services"]
        self.assertAlmostEqual(row.share_change_pp, 50-1200/1900*100)
        self.assertEqual(row.first_peak, "2022-Q2")

    def test_missing_quarter(self):
        with self.assertRaises(ValueError):
            panel(self.counts[self.counts.quarter != "2020-Q1"], self.rates)
