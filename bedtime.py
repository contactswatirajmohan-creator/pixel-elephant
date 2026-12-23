"""Tucks him in: the pillow, the quilt, and when it's time to get up."""

from datetime import timedelta

from PySide6.QtGui import QColor

import diary
from elephant_art import FRAMES, QUILT
from pixels import INK, draw_elephant

EVENING, MORNING = 20, 7  # on the clock
NAP = 60  # minutes, when you send him to bed in the daytime
SHEET = QColor("#fdf8ec")
ACROSS = 24  # how much of him is under the quilt. His trunk likes to be out
CHIN = 25  # the row that the quilt comes up to, in front
SQUARE = 5  # how big each patch is
FEET = 31  # where the quilt stops
NIGHTCAP = [
    ".ww.......",
    "wwwvv.....",
    ".wwvvvv...",
    "....vvyyv.",
    "...vvvvyyv",
    "..vvyyvvvv",
    "..wwwwwwww",
]


def wakes_at():
    """The next morning. If you send him to bed in the daytime, it's only a nap."""
    now = diary.now()
    if MORNING <= now.hour < EVENING:
        return now + timedelta(minutes=NAP)
    morning = now.replace(hour=MORNING, minute=0, second=0, microsecond=0)
    return morning if now.hour < MORNING else morning + timedelta(days=1)


def top_of_quilt(frame, x):
    """It goes over his back, and then down to his chin."""
    if x > 13:
        return CHIN
    if x > 10:
        return CHIN - 2 * (13 - x)
    back = next(y for y, row in enumerate(FRAMES[frame]) if row[max(x, 1)] != ".")
    return max(back - 1, 16)


def draw_in_bed(painter, frame, scale, mirrored=False, wearing=None):
    """Him, in one of his "nap" pictures, with the quilt pulled up."""
    clothes = {**(wearing or {}), "hat": NIGHTCAP}

    def spot(x, y, wide, tall, colour):
        left = 32 - x - wide if mirrored else x
        painter.fillRect(left * scale, y * scale, wide * scale, tall * scale, colour)

    draw_elephant(painter, frame, scale, mirrored, wearing=clothes)
    for x in range(ACROSS):
        top = top_of_quilt(frame, x)
        spot(x, top, 1, 1, INK)
        for y in range(top + 1, FEET):
            patch = (x // SQUARE + (y - 1) // SQUARE * 2) % len(QUILT)
            spot(x, y, 1, 1, QColor(QUILT[patch]))
        if x > 10:  # the sheet is folded over, where it's near his face
            spot(x, top + 1, 1, 2, SHEET)
    top = top_of_quilt(frame, 0)
    spot(0, top, 1, FEET - top, INK)
    spot(ACROSS - 1, CHIN, 1, FEET - CHIN, INK)
    spot(0, FEET - 1, ACROSS, 1, INK)
