import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import closes_reader


class PublicDemoMarketDataTests(unittest.TestCase):
    def test_public_demo_disables_configured_lseg_inputs_by_default(self):
        filed = datetime(2026, 12, 1, tzinfo=timezone.utc)
        env = {"LSEG_APP_KEY": "not-used", "LSEG_CLOSES_FILE": "outside.csv"}

        with patch.object(closes_reader, "_lseg_close") as lseg_close, patch.object(
            closes_reader, "_csv_close"
        ) as csv_close:
            self.assertIsNone(closes_reader.get_last_close("MSFT", filed, env))
            self.assertEqual(closes_reader.closes_between("MSFT", "2026-01-01", "2026-02-01", env), [])

        lseg_close.assert_not_called()
        csv_close.assert_not_called()

    def test_local_lseg_mode_requires_explicit_opt_in(self):
        filed = datetime(2026, 12, 1, tzinfo=timezone.utc)
        close = closes_reader.Close("MSFT", "2026-11-30", 500.0, "LSEG", "MSFT.O")
        with patch.object(closes_reader, "_lseg_close", return_value=close) as lseg_close:
            result = closes_reader.get_last_close(
                "MSFT", filed, {"PUBLIC_DEMO": "false", "LSEG_APP_KEY": "local-key"}
            )

        self.assertEqual(result, close)
        lseg_close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
