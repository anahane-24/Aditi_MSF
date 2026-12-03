import io
import unittest

import desk_pipeline


class ConsoleOutputTests(unittest.TestCase):
    def test_write_console_replaces_characters_not_supported_by_windows_console(self) -> None:
        buffer = io.BytesIO()
        stream = io.TextIOWrapper(buffer, encoding="cp1252")

        desk_pipeline.write_console("SEC text contains \ufffd", stream)

        self.assertEqual(buffer.getvalue(), b"SEC text contains ?")


if __name__ == "__main__":
    unittest.main()
