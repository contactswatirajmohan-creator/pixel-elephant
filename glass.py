"""Draws a glass that fills up: a day, a week or a month of your habits."""

from PySide6.QtGui import QColor

from pixels import INK, draw_rows

WIDE = 14  # chunky pixels across
TALL = 16  # and down, with room for the lemon on top
LEMONADE = QColor("#f6c844")
EMPTY = QColor("#ffffff")

# k is the glass itself, and w is where the lemonade goes
GLASS = [
    "..............",
    "..............",
    "..............",
    ".k..........k.",
    ".kwwwwwwwwwwk.",
    ".kwwwwwwwwwwk.",
    ".kwwwwwwwwwwk.",
    ".kwwwwwwwwwwk.",
    "..kwwwwwwwwk..",
    "..kwwwwwwwwk..",
    "..kwwwwwwwwk..",
    "..kwwwwwwwwk..",
    "..kwwwwwwwwk..",
    "...kwwwwwwk...",
    "...kwwwwwwk...",
    "...kkkkkkkk...",
]
FIRST, LAST = 4, 14  # the rows that lemonade can fill

# A full glass gets a slice of lemon. y is the skin, and j is the inside
LEMON = [
    "........yyyy..",
    ".......yjjjjy.",
    ".......yjyjjy.",
    ".......yjjyjy.",
    "........yyyy..",
]
LEMON_COLOURS = {"y": "#d99a1c", "j": "#fff3b8"}


def rows_full(part):
    """How many rows to fill. Only a full glass looks full, and a drop shows."""
    rows = LAST - FIRST + 1
    if part <= 0:
        return 0
    if part >= 1:
        return rows
    return min(max(1, round(part * rows)), rows - 1)


def draw_glass(painter, x, y, part, scale):
    """Part is how full it is, from 0 to 1."""
    painter.save()
    painter.translate(x, y)
    top = LAST + 1 - rows_full(part)
    for down, row in enumerate(GLASS):
        colour = LEMONADE if down >= top else EMPTY
        for across, letter in enumerate(row):
            if letter != ".":
                inside = INK if letter == "k" else colour
                painter.fillRect(across * scale, down * scale, scale, scale, inside)
    if part >= 1:
        draw_rows(painter, LEMON, LEMON_COLOURS, scale, mirrored=False)
    painter.restore()
