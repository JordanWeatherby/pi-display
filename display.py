from PIL import Image, ImageDraw
from config import (
    DISPLAY_H,
    DISPLAY_W,
    weather,
    # last_fm,  # Last.fm disabled: API access has been shut down
    TUBE_LINES,
    FONT_SM,
    FONT_MD,
    FONT_LG,
    ICON_SIZE_SM,
    PADDING,
    PADDING_SM,
)
from modules.co2 import draw_co2, read_file as read_co2_file
from modules.temp import draw_temp, read_file as read_temp_file
# Last.fm disabled: API access has been shut down
# from modules.last_fm import draw_lastfm_info, get_lastfm_data
from modules.tube import draw_tube_status, get_tube_status
from utils.util_dates import (
    draw_last_updated,
    draw_todays_date,
    draw_progress_bar,
)
from modules.weather import draw_weather, get_weather_data


class Display:
    def __init__(self, epd):
        self.epd = epd
        self.image = Image.new("1", (DISPLAY_W, DISPLAY_H), 255)
        self.draw = ImageDraw.Draw(self.image)

    def draw_all(self):
        draw_todays_date(self.draw)

        weather_config = {
            **weather,
            "font_lg": FONT_LG,
            "font_md": FONT_MD,
            "icon_size_sm": ICON_SIZE_SM,
            "padding": PADDING,
            "padding_sm": PADDING_SM,
        }
        weather_data = get_weather_data(weather_config)
        draw_weather(self.image, self.draw, weather_data, weather_config)

        tube_config = {"tube_lines": TUBE_LINES, "font_sm": FONT_SM}
        tube_data = get_tube_status(tube_config)
        draw_tube_status(self.draw, tube_data, tube_config)

        co2_config = {
            "co2_log": "../co2.log",
            "display_h": DISPLAY_H,
            "font_sm": FONT_SM,
        }
        co2_data = read_co2_file(co2_config)
        draw_co2(self.draw, co2_data, co2_config)

        temp_data = read_temp_file()
        draw_temp(self.draw, temp_data, FONT_SM)

        # Last.fm disabled: API access has been shut down
        # lastfm_config = {**last_fm, "display_h": DISPLAY_H, "font_sm": FONT_SM}
        # lastfm_data = {
        #     "track": get_lastfm_data(lastfm_config, "track"),
        #     "artist": get_lastfm_data(lastfm_config, "artist"),
        # }
        # draw_lastfm_info(self.image, self.draw, lastfm_data, lastfm_config)

        draw_progress_bar(self.draw)
        draw_last_updated(self.draw, DISPLAY_W)

    def display(self):
        self.image = self.image.rotate(180)
        self.epd.display(self.epd.getbuffer(self.image))
