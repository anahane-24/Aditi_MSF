import unittest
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
        def row(tag, val):
            return {
                "form": "10-K",
                "filed": "2026-02-25",
                "start": "2025-01-27",
                "end": "2026-01-25",
                "fp": "FY",
                "fy": 2026,
                "accn": "0001045810-26-000021",
                "val": val,
            }

        payload = {
            "facts": {
                "us-gaap": {
                    "Revenues": {"units": {"USD": [row("Revenues", 200_000_000_000)]}},
                    "PaymentsToAcquireProductiveAssets": {
                        "units": {"USD": [row("PaymentsToAcquireProductiveAssets", -6_042_000_000)]}
                    },
                }
            }
        }
        filing = {"report_date": "2026-01-25", "date": "2026-02-25"}
        with patch.object(desk_steps, "json_get", return_value=payload):
            facts = desk_steps.get_facts("0001045810", "test-agent", filing)

        self.assertEqual(facts["capex"]["tag"], "PaymentsToAcquireProductiveAssets")
        self.assertEqual(facts["capex"]["val"], -6_042_000_000)


if __name__ == "__main__":
    unittest.main()
