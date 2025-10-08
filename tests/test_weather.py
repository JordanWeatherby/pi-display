import unittest
from unittest.mock import patch
from modules.weather import get_weather_data
from utils.weather_data import WeatherData


class TestWeather(unittest.TestCase):
    @patch("modules.weather.fetch_weather_data")
    def test_get_weather_data_success(self, mock_fetch):
        mock_fetch.return_value = {
            "cod": 200,
            "weather": [
                {
                    "id": 800,
                    "main": "Clear",
                }
            ],
            "main": {
                "temp": 20,
                "humidity": 50,
            },
            "sys": {
                "sunrise": 1665204000,
                "sunset": 1665243600,
            },
            "timezone": 3600,
        }

        config = {
            "api_key": "test_key",
            "lat": "test_lat",
            "lon": "test_lon",
        }

        weather_data = get_weather_data(config)

        self.assertIsInstance(weather_data, WeatherData)
        self.assertEqual(weather_data.current_temp, "20°")
        self.assertEqual(weather_data.current_humidity, "50%")
        self.assertEqual(weather_data.current_desc, "Clear")
        self.assertEqual(weather_data.sunrise, "05:40")
        self.assertEqual(weather_data.sunset, "16:40")

    @patch("modules.weather.fetch_weather_data")
    def test_get_weather_data_api_error(self, mock_fetch):
        mock_fetch.return_value = {"cod": 401, "message": "Invalid API key"}

        config = {
            "api_key": "test_key",
            "lat": "test_lat",
            "lon": "test_lon",
        }

        weather_data = get_weather_data(config)

        self.assertIsNone(weather_data)

    @patch("modules.weather.fetch_weather_data")
    def test_get_weather_data_fetch_error(self, mock_fetch):
        mock_fetch.return_value = None

        config = {
            "api_key": "test_key",
            "lat": "test_lat",
            "lon": "test_lon",
        }

        weather_data = get_weather_data(config)

        self.assertIsNone(weather_data)


if __name__ == "__main__":
    unittest.main()
