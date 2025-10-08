import unittest
from unittest.mock import patch
from modules.last_fm import get_lastfm_data


class TestLastFM(unittest.TestCase):
    @patch("modules.last_fm.fetch_lastfm_data")
    def test_get_lastfm_data_track_success(self, mock_fetch):
        mock_fetch.return_value = {
            "toptracks": {
                "track": [
                    {
                        "name": "Test Track",
                        "artist": {"name": "Test Artist"},
                        "playcount": "100",
                    }
                ]
            }
        }

        config = {
            "api_key": "test_key",
            "user_name": "test_user",
        }

        lastfm_data = get_lastfm_data(config, "track")

        self.assertEqual(lastfm_data["name"], "Test Track")
        self.assertEqual(lastfm_data["artist"], "Test Artist")
        self.assertEqual(lastfm_data["plays"], "100")

    @patch("modules.last_fm.fetch_lastfm_data")
    def test_get_lastfm_data_artist_success(self, mock_fetch):
        mock_fetch.return_value = {
            "topartists": {
                "artist": [
                    {
                        "name": "Test Artist",
                        "playcount": "200",
                    }
                ]
            }
        }

        config = {
            "api_key": "test_key",
            "user_name": "test_user",
        }

        lastfm_data = get_lastfm_data(config, "artist")

        self.assertEqual(lastfm_data["name"], "Test Artist")
        self.assertEqual(lastfm_data["plays"], "200")

    @patch("modules.last_fm.fetch_lastfm_data")
    def test_get_lastfm_data_fetch_error(self, mock_fetch):
        mock_fetch.return_value = None

        config = {
            "api_key": "test_key",
            "user_name": "test_user",
        }

        lastfm_data = get_lastfm_data(config, "track")

        self.assertIsNone(lastfm_data)


if __name__ == "__main__":
    unittest.main()
