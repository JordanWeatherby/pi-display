import logging

import utils.epd4in2 as epd4in2
from display import Display
from utils.util_dates import get_current_date_time
from utils.util_logging import set_logging_config


def main():
    set_logging_config()

    try:
        logging.info("********* Initializing display refresh *********")

        # Init display
        epd = epd4in2.EPD()
        epd.init()

        # Create a Display object
        display = Display(epd)

        # Draw all the things
        display.draw_all()

        # Display the image
        display.display()

        logging.debug("Going to Sleep...")
        epd.sleep()

        logging.info("Completed refresh " + get_current_date_time())

    except IOError:
        logging.exception("IOError")

    except KeyboardInterrupt:
        logging.warning("ctrl + c:")
        epd4in2.epdconfig.module_exit()
        exit()


if __name__ == "__main__":
    main()
