import csv
import unittest
from decimal import Decimal

from analyze import ROOT, SECTORS, compare


class VacancyTest(unittest.TestCase):
    def test_rates_and_changes(self):
        with (ROOT / "data/vacancies.csv").open(encoding="utf-8-sig") as f:
            values = {(r["industry"], r["quarter"]): r["job_vacancy_rate"]
                      for r in csv.DictReader(f)}
        result = compare()
        self.assertEqual(set(result.index), set(SECTORS))
        for sector, row in result.iterrows():
            before, after = [Decimal(values[sector, q]) for q in ("2025-Q2", "2026-Q2")]
            self.assertEqual(list(row), list(map(float, [before, after, after - before])))

    def test_order(self):
        self.assertTrue(compare()["2026-Q2"].is_monotonic_decreasing)
