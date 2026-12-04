import unittest
from pathlib import Path

import agent_team
import source_report


class SourceReportTests(unittest.TestCase):
    def test_find_fact_line_prefers_label_and_value(self) -> None:
        lines = [
            "Other line with 402,836",
            "Total revenues | $ | 350,018 | $ | 402,836 |",
        ]
        fact = {"val": 402_836_000_000, "unit": "USD"}
        self.assertEqual(source_report.find_fact_line(lines, "total_revenue", fact), 2)

    def test_value_format_preserves_current_debt_scale(self) -> None:
        fact = {"val": 1_996_000_000, "unit": "USD"}
        self.assertEqual(source_report._display_value(fact), "$1,996 million")

    def test_value_format_preserves_thousands_below_one_million(self) -> None:
        fact = {"val": 129_039_123_000, "unit": "USD"}
        self.assertEqual(source_report._display_value(fact), "$129,039.123 million")

    def test_diluted_shares_display_exact_base_unit_value(self) -> None:
        fact = {"val": 14_720_306_000, "unit": "shares"}
        self.assertEqual(source_report._display_value(fact), "14,720,306,000 shares")

    def test_diluted_shares_source_claim_keeps_exact_value(self) -> None:
        fact = {
            "val": 14_720_306_000,
            "unit": "shares",
            "tag": "WeightedAverageNumberOfDilutedSharesOutstanding",
            "end": "2026-09-26",
        }
        claim = source_report._fact_claim(
            "diluted_shares", "Diluted shares", fact, "10-K.txt", 123, "0001"
        )
        self.assertIn("14,720,306,000 shares", claim)
        self.assertNotIn("14,720 million shares", claim)

    def test_diluted_shares_correction_keeps_exact_value(self) -> None:
        fact = {
            "val": 14_720_306_000,
            "unit": "shares",
            "tag": "WeightedAverageNumberOfDilutedSharesOutstanding",
            "file": "facts.json",
            "end": "2026-09-26",
        }
        correction = agent_team.fact_correction(fact, [])
        self.assertIn("14,720,306,000 shares", correction)

    def test_current_debt_line_can_use_value_when_label_is_separate(self) -> None:
        lines = ["Current portion of long-term debt", "| ( 999 ) | ( 1,996 ) |"]
        fact = {"val": 1_996_000_000, "unit": "USD"}
        self.assertEqual(source_report.find_fact_line(lines, "current_debt", fact), 2)

    def test_number_token_does_not_match_suffix_of_larger_number(self) -> None:
        lines = [
            "Revenue increased $19.2 billion.",
            "Current portion of long-term debt was $9.2 billion.",
        ]
        fact = {"val": 9_227_000_000, "unit": "USD"}
        self.assertEqual(source_report.find_fact_line(lines, "current_debt", fact), 2)

    def test_depreciation_matches_rounded_billions_in_saved_filing_text(self) -> None:
        cases = [
            ("Depreciation expense on property, plant and equipment was $ 8.7 billion, $ 8.0 billion and $ 8.2 billion during 2026, 2025 and 2024, respectively.", 8_700_000_000),
            ("During fiscal years 2026, 2025, and 2024, depreciation expense was $ 34.3 billion, $ 22.0 billion, and $ 15.2 billion, respectively.", 34_300_000_000),
        ]
        for line, value in cases:
            with self.subTest(value=value):
                fact = {"val": value, "unit": "USD"}
                self.assertEqual(source_report.find_fact_line([line], "depreciation", fact), 1)

    def test_capex_fact_matches_nvidia_filing_label(self) -> None:
        line = "Purchases related to property and equipment and intangible assets | ( 6,042 ) |"
        fact = {"val": -6_042_000_000, "unit": "USD"}
        self.assertEqual(source_report.find_fact_line([line], "capex", fact), 1)

    def test_source_fact_claim_includes_saved_filing_line(self) -> None:
        fact = {"val": 8_700_000_000, "unit": "USD", "tag": "Depreciation", "end": "2026-09-26"}
        claim = source_report._fact_claim("depreciation", "Depreciation", fact, "10-K.txt", 949, "0001")
        self.assertIn("10-K.txt, line 949", claim)

    def test_direct_fact_insight_does_not_need_ratio_arithmetic(self) -> None:
        claim = "Revenue: $402,836 million; tag `Revenues`."
        insight = claim.replace("Revenue:", "Insight: Revenue was")
        self.assertEqual(insight, "Insight: Revenue was $402,836 million; tag `Revenues`.")

    def test_fact_claim_has_one_value_and_one_period(self) -> None:
        fact = {
            "val": 129_039_000_000,
            "prior_val": 112_390_000_000,
            "unit": "USD",
            "tag": "OperatingIncomeLoss",
            "end": "2025-12-31",
        }
        claim = source_report._fact_claim(
            "operating_income", "Operating income", fact, "10-K.txt", 650, "0001"
        )
        self.assertIn("$129,039 million", claim)
        self.assertNotIn("112,390", claim)
        self.assertEqual(claim.count("period end"), 1)
        self.assertIn("Form 10-K accession 0001", claim)
        self.assertIn("10-K.txt, line 650", claim)


if __name__ == "__main__":
    unittest.main()
