class WeatherData:
    sunrise_icon = "assets/icons/sunrise.png"
    sunset_icon = "assets/icons/sunset.png"

    def __init__(self):
        self.current = ""
        self.current_temp = ""
        self.current_humidity = ""
        self.current_icon = ""
        self.current_icon_id = ""
        self.current_desc = ""
        self.sunrise = ""
        self.sunset = ""

    def get_sunrise_icon(self):
        return self.sunrise_icon

    def get_sunset_icon(self):
        return self.sunset_icon
