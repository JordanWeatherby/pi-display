import unittest
from unittest.mock import patch
from modules.tube import get_tube_status


class TestTube(unittest.TestCase):
    @patch("modules.tube.fetch_tube_status")
    def test_get_tube_status_success(self, mock_fetch):
        mock_fetch.return_value = [
            {
                "name": "Northern",
                "lineStatuses": [{"statusSeverityDescription": "Good Service"}],
            },
            {
                "name": "Victoria",
                "lineStatuses": [{"statusSeverityDescription": "Minor Delays"}],
            },
        ]

        config = {"tube_lines": ["Northern", "Victoria"]}

        tube_data = get_tube_status(config)

        self.assertEqual(len(tube_data), 2)
        self.assertEqual(tube_data[0][0], "Northern")
        self.assertEqual(tube_data[0][1], "Good Service")
        self.assertEqual(tube_data[1][0], "Victoria")
        self.assertEqual(tube_data[1][1], "Minor Delays")

    @patch("modules.tube.fetch_tube_status")
    def test_get_tube_status_fetch_error(self, mock_fetch):
        mock_fetch.return_value = None

        config = {"tube_lines": ["Northern", "Victoria"]}

        tube_data = get_tube_status(config)

        self.assertIsNone(tube_data)


if __name__ == "__main__":
    unittest.main()
