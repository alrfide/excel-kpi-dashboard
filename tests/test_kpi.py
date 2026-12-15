import sys
import unittest
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from kpi import analyse, read_rows, render, to_decimal  # noqa: E402

ROWS = [
    {"date": "2026-10-03", "category": "أ", "amount": "100"},
    {"date": "2026-10-20", "category": "ب", "amount": "50.5"},
    {"date": "2026-11-01", "category": "أ", "amount": "200"},
    {"date": "2026-11-02", "category": "أ", "amount": "غير رقمي"},
]


class KpiTests(unittest.TestCase):
    def test_to_decimal(self):
        self.assertEqual(to_decimal("1,250.5"), Decimal("1250.5"))
        self.assertIsNone(to_decimal("abc"))
        self.assertIsNone(to_decimal(None))

    def test_totals_and_skipped(self):
        s = analyse(ROWS, "amount", "category", "date")
        self.assertEqual(s["count"], 3)
        self.assertEqual(s["skipped"], 1)
        self.assertEqual(s["total"], Decimal("350.5"))
        self.assertEqual(s["max"], Decimal("200"))

    def test_groups_sorted_desc(self):
        s = analyse(ROWS, "amount", "category")
        self.assertEqual(s["groups"][0], ("أ", Decimal("300")))

    def test_months(self):
        s = analyse(ROWS, "amount", date_col="date")
        self.assertEqual(s["months"], [("2026-10", Decimal("150.5")), ("2026-11", Decimal("200"))])

    def test_empty(self):
        s = analyse([], "amount")
        self.assertEqual(s["total"], Decimal(0))
        self.assertEqual(s["average"], Decimal(0))

    def test_render_rtl_and_escaping(self):
        s = analyse([{"g": "<script>", "amount": "10"}], "amount", "g")
        page = render(s, "تقرير <b>")
        self.assertIn('dir="rtl"', page)
        self.assertNotIn("<script>", page)
        self.assertIn("&lt;script&gt;", page)

    def test_sample_csv(self):
        sample = Path(__file__).parent.parent / "samples" / "sales.csv"
        s = analyse(read_rows(str(sample)), "amount", "category", "date")
        self.assertEqual(s["count"], 6)
        self.assertEqual(s["total"], Decimal("5300"))


if __name__ == "__main__":
    unittest.main()
