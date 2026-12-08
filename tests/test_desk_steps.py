import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import desk_steps


class DeskStepsFactTests(unittest.TestCase):
    def test_plain_text_decodes_utf8_punctuation(self):
        raw = "Quarter – bullet • analyst’s “note”".encode("utf-8")

        self.assertEqual(desk_steps.plain_text(raw), "Quarter – bullet • analyst’s “note”")

    def test_depreciation_uses_fixed_asset_xbrl_tag_when_narrow_tag_is_absent(self):
        def row(val):
            return {
                "form": "10-K",
                "filed": "2026-03-02",
                "start": "2025-02-01",
                "end": "2026-01-31",
                "fp": "FY",
                "fy": 2025,
                "accn": "0001108524-26-000060",
                "val": val,
            }

        payload = {
            "facts": {
                "us-gaap": {
                    "RevenueFromContractWithCustomerExcludingAssessedTax": {
                        "units": {"USD": [row(41_525_000_000)]}
                    },
                    "DepreciationDepletionAndAmortization": {
                        "units": {"USD": [row(1_200_000_000)]}
                    },
                    "DepreciationAndAmortization": {
                        "units": {"USD": [row(3_631_000_000)]}
                    },
                }
            }
        }
        filing = {"report_date": "2026-01-31", "date": "2026-03-02"}
        with patch.object(desk_steps, "json_get", return_value=payload):
            facts = desk_steps.get_facts("0001108524", "test-agent", filing)

        self.assertEqual(facts["depreciation"]["tag"], "DepreciationDepletionAndAmortization")
        self.assertEqual(facts["depreciation"]["val"], 1_200_000_000)

    def test_capex_uses_alternate_productive_assets_concept(self):
        def row(val, *, start="2025-01-27", end="2026-01-25", fy=2026):
            return {
                "form": "10-K",
                "filed": "2026-02-25",
                "start": start,
                "end": end,
                "fp": "FY",
                "fy": fy,
                "accn": "0001045810-26-000021",
                "val": val,
            }

        payload = {
            "facts": {
                "us-gaap": {
                    "Revenues": {"units": {"USD": [row(200_000_000_000)]}},
                    # The preferred candidate has a prior-year fact only.
                    # The reader must choose the alternate tag for revenue's year.
                    "PaymentsToAcquirePropertyPlantAndEquipment": {
                        "units": {
                            "USD": [
                                row(-5_000_000_000, start="2024-01-29", end="2025-01-26", fy=2025)
                            ]
                        }
                    },
                    "PaymentsToAcquireProductiveAssets": {
                        "units": {"USD": [row(-6_042_000_000)]}
                    },
                }
            }
        }
        filing = {"report_date": "2026-01-25", "date": "2026-02-25"}
        with patch.object(desk_steps, "json_get", return_value=payload):
            facts = desk_steps.get_facts("0001045810", "test-agent", filing)

        self.assertEqual(facts["capex"]["tag"], "PaymentsToAcquireProductiveAssets")
        self.assertEqual(facts["capex"]["val"], -6_042_000_000)
        self.assertEqual(facts["capex"]["start"], facts["total_revenue"]["start"])
        self.assertEqual(facts["capex"]["end"], facts["total_revenue"]["end"])
        self.assertEqual(facts["capex"]["fy"], facts["total_revenue"]["fy"])
        self.assertEqual(facts["capex"]["accn"], facts["total_revenue"]["accn"])

    def test_missing_capex_has_a_clear_error(self):
        facts = {
            "total_revenue": {"val": 100},
            "operating_income": {"val": 20},
            "net_income": {"val": 10},
            "diluted_eps": {"val": 1},
            "equity": {"val": 50},
            "cash_from_operations": {"val": 15},
        }

        with self.assertRaisesRegex(
            ValueError,
            r"Required XBRL fact 'capex' is missing.*PaymentsToAcquireProductiveAssets",
        ):
            desk_steps.print_ratios(facts, None)

    def test_free_cash_flow_prints_the_desk_definition(self):
        facts = {
            "total_revenue": {"val": 100},
            "operating_income": {"val": 20},
            "net_income": {"val": 10},
            "diluted_eps": {"val": 1},
            "equity": {"val": 50},
            "cash_from_operations": {"val": 15},
            "capex": {"val": -4},
        }
        output = io.StringIO()

        with redirect_stdout(output):
            desk_steps.print_ratios(facts, None)

        self.assertIn("cash from operations minus gross property-and-equipment purchases", output.getvalue())
        self.assertIn("not net of asset-sale proceeds or incentives", output.getvalue())
        self.assertIn("15.0 - 4.0 = 11.0", output.getvalue())


if __name__ == "__main__":
    unittest.main()
