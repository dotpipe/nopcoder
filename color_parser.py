import pygame


def parse_color(c):

    # HEX format: "#RRGGBB"
    if isinstance(c, str) and c.startswith("#"):

        c = c.lstrip("#")

        return (
            int(c[0:2], 16),
            int(c[2:4], 16),
            int(c[4:6], 16)
        )

    # named colors
    if isinstance(c, str):

        COLORS = {
            "red": (255, 0, 0),
            "green": (0, 255, 0),
            "blue": (0, 120, 255),
            "white": (255, 255, 255),
            "black": (0, 0, 0),
            "cyan": (0, 200, 255),
            "yellow": (255, 255, 0),
        }

        return COLORS.get(c.lower(), (255, 255, 255))

    # already RGB
    return tuple(c)