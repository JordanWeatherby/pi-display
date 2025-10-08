import logging
import random
from utils.util_formatting import get_xsmall_icon
from utils.util_os import get_absolute_path
from utils.util_formatting import trim_text

from utils.util_fetch import fetch

PERIODS = {
    "overall": "Top All Time",
    "7day": "Top 7 Days",
    "1month": "Top 1 Month",
    "3month": "Top 3 Months",
    "6month": "Top 6 Months",
    "12month": "Top 1 Year",
}

PERIOD = random.choice(list(PERIODS))


def fetch_lastfm_data(config, method, period):
    return fetch(
        f"http://ws.audioscrobbler.com/2.0/?method={method}&api_key={config['api_key']}"
        f"&user={config['user_name']}&format=json&limit=1&period={period}"
    )


def get_lastfm_data(config, data_type):
    if data_type == "track":
        results = fetch_lastfm_data(config, "user.gettoptracks", PERIOD)
        if results is None:
            return None
        top_data = results["toptracks"]["track"][0]
        name = top_data["name"]
        artist = top_data["artist"]["name"]
        plays = top_data["playcount"]
        return {"name": name, "artist": artist, "plays": plays}
    elif data_type == "artist":
        results = fetch_lastfm_data(config, "user.gettopartists", PERIOD)
        if results is None:
            return None
        top_data = results["topartists"]["artist"][0]
        name = top_data["name"]
        plays = top_data["playcount"]
        return {"name": name, "plays": plays}
    return None


def _draw_lastfm_item(
    Himage, draw, start_x, start_y, icon_path, data, font_sm, is_track=False
):
    if data is not None:
        name = trim_text(data["name"], 18)
        plays = data["plays"]
        text = f"{name} ({plays})"
        if is_track:
            artist = trim_text(data["artist"], 18)
            text = f"{name} - {artist} ({plays})"

        Himage.paste(get_xsmall_icon(get_absolute_path(icon_path)), (start_x, start_y))
        draw.text(
            (start_x + 23, start_y - 3),
            text,
            font=font_sm,
            fill=0,
        )
    else:
        logging.warning("Last.fm data was not retrieved.")


def draw_lastfm_info(Himage, draw, lastfm_data, config):
    start_x = 1
    start_y = config["display_h"] - 74

    period_name = PERIODS[PERIOD]
    draw.text((start_x + 5, start_y), period_name + ":", font=config["font_sm"], fill=0)

    track_data = lastfm_data["track"]
    artist_data = lastfm_data["artist"]

    _draw_lastfm_item(
        Himage,
        draw,
        start_x,
        start_y + 21,
        "assets/icons/cd.png",
        track_data,
        config["font_sm"],
        is_track=True,
    )
    _draw_lastfm_item(
        Himage,
        draw,
        start_x,
        start_y + 39,
        "assets/icons/person.png",
        artist_data,
        config["font_sm"],
    )
