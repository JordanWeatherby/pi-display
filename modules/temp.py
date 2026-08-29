import logging
import math
import os


def read_file():
    try:
        with os.popen("tail -n 2 ../temp.log") as file:
            lines = file.read().strip()
            logging.info(f"temp reading: {lines}")

        if not lines:
            return None

        return [float(line) for line in lines.splitlines() if line.strip()]
    except (IndexError, ValueError, OSError):
        return None


def draw_temp(draw, temp_data, font_sm):
    if temp_data is not None:
        x = 30
        y = 150
        text = f"{temp_data[1]:.0f}°C | {temp_data[0]:.0f}%"
        draw.text((x, y), text, font=font_sm, fill=0)
    else:
        logging.warn("temp data was not retrieved.")
