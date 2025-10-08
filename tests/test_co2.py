import unittest
from unittest.mock import patch, mock_open
from modules.co2 import read_file


class TestCo2(unittest.TestCase):
    @patch("os.popen")
    def test_read_file_success(self, mock_popen):
        mock_popen.return_value.__enter__.return_value.read.return_value = (
            "co2 100\nco2 200\nco2 300"
        )

        config = {"co2_log": "/path/to/co2.log"}

        co2_data = read_file(config)

        self.assertEqual(co2_data, [100, 200, 300])

    @patch("os.popen")
    def test_read_file_empty(self, mock_popen):
        mock_popen.return_value.__enter__.return_value.read.return_value = ""

        config = {"co2_log": "/path/to/co2.log"}

        co2_data = read_file(config)

        self.assertIsNone(co2_data)

    @patch("os.popen")
    def test_read_file_error(self, mock_popen):
        mock_popen.side_effect = OSError

        config = {"co2_log": "/path/to/co2.log"}

        co2_data = read_file(config)

        self.assertIsNone(co2_data)


if __name__ == "__main__":
    unittest.main()
