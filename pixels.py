"""Draws the elephant and its paper, wherever they are needed."""

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor

import things_art
from elephant_art import COLOURS, FRAMES

PIXEL = 2  # how big one chunky pixel is on the paper
PAPER = QColor("#fdf8ec")
INK = QColor("#3e3c4e")
HOVER = QColor("#f6ecd0")  # a slightly darker shade of the paper
LINK = QColor("#a06a00")


def wrap_for(text, letters, width):
    """Start new lines between words. Only split a word if it is too long to fit."""
    longest = max((letters.horizontalAdvance(word) for word in text.split()), default=0)
    if longest > width:
        return Qt.TextFlag.TextWrapAnywhere
    return Qt.TextFlag.TextWordWrap


def draw_elephant(painter, frame, scale, mirrored=False):
    draw_rows(painter, FRAMES[frame], COLOURS, scale, mirrored)


def draw_thing(painter, rows, scale, mirrored=False):
    draw_rows(painter, rows, things_art.COLOURS, scale, mirrored)


def draw_door(painter, colour, is_open, scale):
    rows = things_art.DOOR_OPEN if is_open else things_art.DOOR_SHUT
    draw_rows(painter, rows, {**things_art.COLOURS, "k": colour}, scale, False)


def draw_rows(painter, rows, colours, scale, mirrored):
    for y, row in enumerate(rows):
        if mirrored:
            row = row[::-1]  # read the row backwards: a mirror image
        for x, letter in enumerate(row):
            if letter != ".":
                colour = QColor(colours[letter])
                painter.fillRect(x * scale, y * scale, scale, scale, colour)


def draw_paper(painter, top, width, height):
    """The outline, then the paper inside it, with stepped pixel corners."""
    for colour, edge in ((INK, 0), (PAPER, PIXEL)):
        for step in range(3):
            side = edge + (2 - step) * PIXEL
            ends = edge + step * PIXEL
            painter.fillRect(
                side, top + ends, width - 2 * side, height - 2 * ends, colour
            )
