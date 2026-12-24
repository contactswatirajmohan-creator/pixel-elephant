"""Draws his world: eight places in a row. The dark ones haven't opened yet."""

import math
import random

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import light
import sun
from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    GROUND,
    HERO,
    LABELS,
    PLACE,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)
from world_places import PLACES

LEFT_EDGE = 2  # a little room before the first place
NORTHERN_LIGHTS = [QColor(122, 230, 180, 70), QColor(180, 150, 240, 60)]


class World(Land):
    """Like the land, but it's all of his world. Click a place to go there."""

    picked_place = Signal(int)
    stride = 4

    def __init__(self):
        super().__init__()
        self.open = 1
        self.lit_by = None  # which sky it was drawn under
        self.place = 0

    def show_world(self, how_many_open, place):
        self.place = place
        now = (how_many_open, sun.sky_now())
        if now != (self.open, self.lit_by):
            self.open, self.lit_by = now
            self.background = self.draw_background()
        self.update()

    def spot_of(self, place):
        place = place if isinstance(place, int) else 0
        return LEFT_EDGE + place * PLACE + (PLACE - HERO) // 2

    def mousePressEvent(self, event):
        number = int(event.position().x() / ZOOM - LEFT_EDGE) // PLACE
        if 0 <= number < len(PLACES):
            self.picked_place.emit(number)

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        colours = light.on_world()
        for number, colour in enumerate(colours["sky"]):
            painter.fillRect(0, number * 11, ACROSS, 12, QColor(colour))
        dice = random.Random(8)  # the same "random" stars every time
        for _ in range(60 if light.is_night() else 0):
            spot = (dice.randrange(ACROSS), dice.randrange(38))
            painter.fillRect(*spot, 1, 1, CREAM)
        for x in range(0, ACROSS if light.is_night() else 0, 2):  # curtains of light
            for number, colour in enumerate(NORTHERN_LIGHTS):
                top = 8 + number * 9 + round(5 * math.sin(x / 21 + number * 2))
                painter.fillRect(x, top, 2, 9 + round(4 * math.sin(x / 8)), colour)
        for x in range(ACROSS):
            far = 64 + round(5 * math.sin(x / 23 + 1) + 2 * math.sin(x / 9))
            painter.fillRect(x, far, 1, DOWN, QColor(colours["far hill"]))
        painter.fillRect(0, GROUND - 2, ACROSS, DOWN, QColor(colours["meadow"]))
        for _ in range(90):
            tuft = (dice.randrange(ACROSS), dice.randrange(GROUND, DOWN))
            painter.fillRect(*tuft, 2, 1, QColor(colours["tuft"]))
        for number, draw in enumerate(DRAWINGS):
            left = LEFT_EDGE + number * PLACE
            painter.drawImage(left, 0, picture_of(draw, number < self.open))
        painter.fillRect(0, GROUND + 1, ACROSS, 9, QColor(colours["path edge"]))
        painter.fillRect(0, GROUND + 2, ACROSS, 7, QColor(colours["path"]))
        for number in range(len(DRAWINGS)):
            draw_lantern(painter, LEFT_EDGE + number * PLACE, number < self.open)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_snow(self, painter):
        """No snow. Just fireflies, over the places that are open."""
        for fly in range(self.open * 3):
            left = LEFT_EDGE + fly // 3 * PLACE
            x = left + (fly * 13 + round(5 * math.sin(self.beat / 5 + fly))) % PLACE
            y = GROUND - 8 - (fly * 7 + round(3 * math.cos(self.beat / 7 + fly))) % 34
            if (self.beat + fly * 3) % 9 < 6:
                painter.fillRect(x, y, 1, 1, YELLOW)

    def draw_fog(self, painter):
        """The dark is enough."""

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        for number, place in enumerate(PLACES):
            left = (LEFT_EDGE + number * PLACE) * ZOOM
            box = QRect(left, top, PLACE * ZOOM, LABELS)
            painter.setPen(YELLOW if number == self.place else CREAM)
            words = place["short"] if number < self.open else "?"
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, words)


def picture_of(draw, is_open):
    """A place in its own colours, or only the shape of it."""
    picture = QImage(PLACE, DOWN, QImage.Format.Format_ARGB32_Premultiplied)
    picture.fill(Qt.GlobalColor.transparent)
    painter = QPainter(picture)
    painter.translate(0, GROUND + 1)
    draw(painter)
    if not is_open:  # colour in whatever is there, and nothing else
        mode = QPainter.CompositionMode.CompositionMode_SourceAtop
        painter.setCompositionMode(mode)
        dark = QColor(light.on_world()["still dark"])
        painter.fillRect(0, -DOWN, PLACE, 2 * DOWN, dark)
        if draw is draw_lit_window:
            blocks(painter, "#f6c844", LIT_WINDOW)  # you can see it from everywhere
    painter.end()
    return picture


def draw_lantern(painter, x, is_lit):
    painter.save()
    painter.translate(x, GROUND + 1)
    blocks(painter, "#262432", (0, -12, 1, 12), (0, -12, 4, 1))
    blocks(painter, "#f6c844" if is_lit else "#4b5a5e", (2, -11, 3, 4))
    if is_lit:
        blocks(painter, "#fff3b8", (3, -10, 1, 2))
    painter.restore()


# --- The places. Each one stands on the ground: up is a minus number. ---


def draw_kettle_steps(painter):
    for step in range(9):
        blocks(painter, "#a08a72", (step, -4 * step - 4, 34 - 2 * step, 4))
        blocks(painter, "#c4ab8a", (step, -4 * step - 4, 34 - 2 * step, 1))
    blocks(painter, "#c8505a", (10, -50, 14, 13), (12, -52, 10, 2))
    blocks(painter, "#9e3c48", (20, -50, 4, 13))
    blocks(painter, "#f6c844", (15, -54, 4, 2), (13, -46, 4, 5))
    blocks(painter, "#c8505a", (24, -47, 3, 2), (26, -50, 2, 4))  # the spout
    blocks(painter, "#c8505a", (7, -48, 3, 1), (6, -47, 1, 5), (7, -42, 3, 1))
    blocks(painter, "#fdf8ec", (28, -54, 1, 2), (29, -57, 1, 2), (28, -60, 1, 2))


def draw_lighthouse(painter):
    blocks(painter, "#5d6656", (4, -5, 26, 5), (7, -8, 20, 3))
    for stripe in range(6):
        colour = "#fdf8ec" if stripe % 2 else "#a8424a"
        inset = 10 + stripe // 3
        blocks(painter, colour, (inset, -14 - stripe * 6, 34 - 2 * inset, 6))
    blocks(painter, "#262432", (8, -46, 18, 2), (12, -56, 10, 2), (14, -58, 6, 2))
    blocks(painter, "#f6c844", (13, -54, 8, 8))
    blocks(painter, "#fff3b8", (15, -52, 4, 4))
    for ray in range(4):  # it shines at the town, on the left
        blocks(painter, "#f6e3a0", (9 - ray * 3, -52 + ray, 3, 3))
    blocks(painter, "#262432", (15, -15, 5, 7))


def draw_orchard(painter):
    for x, length in ((6, 16), (17, 24), (28, 14)):  # hanging from the sky
        blocks(painter, "#6b4a34", (x, -80, 2, 80 - 62 + length))
        top = -62 + length
        blocks(painter, "#4e8a5a", (x - 5, top, 12, 6), (x - 3, top + 6, 8, 3))
        blocks(painter, "#3a6e48", (x - 5, top, 12, 2))
        blocks(painter, "#d8484f", (x - 3, top + 3, 2, 2), (x + 3, top + 4, 2, 2))
    blocks(painter, "#d8484f", (12, -26, 2, 2), (23, -34, 2, 2))  # falling up
    blocks(painter, "#c99b6b", (8, -14, 1, 14), (7, -18, 3, 4))  # a very long net
    blocks(painter, "#c99b6b", (18, -6, 12, 6))
    blocks(painter, "#8a6444", (18, -4, 12, 1))
    blocks(painter, "#d8484f", (20, -8, 2, 2), (24, -8, 2, 2), (27, -8, 2, 2))


def draw_launderette(painter):
    blocks(painter, "#5a6fa8", (1, -34, 32, 34))
    blocks(painter, "#435690", (29, -34, 4, 34))
    blocks(painter, "#fdf8ec", (3, -42, 28, 7))
    blocks(painter, "#8a5fc0", (5, -40, 4, 3), (11, -40, 4, 3), (17, -40, 4, 3))
    blocks(painter, "#8a5fc0", (23, -40, 4, 3))
    blocks(painter, "#d9f0ea", (3, -31, 24, 22))
    for x in (4, 12, 20):
        blocks(painter, "#fdf8ec", (x, -20, 7, 11))
        blocks(painter, "#435690", (x + 1, -17, 5, 5))
    blocks(painter, "#9fd3c7", (5, -15, 3, 2), (13, -16, 2, 2))
    blocks(painter, "#f6c844", (22, -16, 2, 2))  # the one that sings
    for step in range(5):  # somebody's hat, drying on the roof
        blocks(painter, "#3d2f6b", (22 + step, -44 - step * 2, 9 - 2 * step, 2))
    blocks(painter, "#f6c844", (25, -47, 1, 1))


def draw_volcano(painter):
    for step in range(12):
        blocks(painter, "#6d4a55", (step, -4 * step - 4, 34 - 2 * step, 4))
        blocks(painter, "#55384a", (30 - step, -4 * step - 4, 4, 4))
    blocks(painter, "#f0884a", (12, -49, 10, 2))
    blocks(painter, "#d8484f", (13, -47, 2, 8), (18, -47, 2, 5))
    blocks(painter, "#262432", (11, -24, 2, 2), (19, -24, 2, 2))  # she's looking away
    blocks(painter, "#e88a90", (8, -21, 3, 2), (21, -21, 3, 2))  # and blushing
    blocks(painter, "#262432", (14, -19, 4, 1))
    blocks(painter, "#d8d4dc", (16, -55, 3, 3), (19, -60, 4, 3), (15, -66, 5, 3))


def draw_whale_stop(painter):
    blocks(painter, "#2f6f86", (0, -7, 34, 7))
    blocks(painter, "#4fa3ae", (0, -8, 34, 1))
    blocks(painter, "#3d5a80", (8, -22, 24, 15), (11, -25, 17, 3), (5, -17, 3, 9))
    blocks(painter, "#2c4465", (28, -28, 3, 6), (26, -30, 7, 2))  # her tail
    blocks(painter, "#b7cbd8", (6, -11, 22, 4))
    blocks(painter, "#fdf8ec", (11, -19, 2, 2))
    blocks(painter, "#262432", (11, -18, 1, 1))
    blocks(painter, "#a9e0e0", (18, -31, 1, 6), (16, -33, 2, 2), (19, -33, 2, 2))
    blocks(painter, "#8a6444", (0, -30, 2, 30), (0, -31, 12, 2))  # the shelter
    blocks(painter, "#f6c844", (2, -44, 9, 9))
    blocks(painter, "#262432", (6, -35, 1, 4), (4, -42, 5, 1), (4, -39, 5, 1))


def draw_observatory(painter):
    blocks(painter, "#8d93ad", (3, -24, 28, 24))
    blocks(painter, "#737993", (27, -24, 4, 24))
    for step in range(6):
        blocks(painter, "#4e8a86", (3 + step, -26 - step * 2, 28 - 2 * step, 2))
    blocks(painter, "#356560", (24, -30, 5, 6))
    blocks(painter, "#262432", (13, -52, 8, 18), (12, -54, 10, 3))
    blocks(painter, "#c99b6b", (14, -34, 6, 14), (15, -20, 4, 9))  # pointing down
    blocks(painter, "#a9e0e0", (15, -11, 4, 2))
    blocks(painter, "#f6c844", (6, -20, 4, 5), (23, -20, 3, 5))
    blocks(painter, "#4e8a5a", (14, -3, 6, 3))


LIT_WINDOW = (19, -40, 6, 7)


def draw_lit_window(painter):
    blocks(painter, "#4a4468", (5, -46, 24, 46), (1, -24, 32, 24))
    blocks(painter, "#38335a", (25, -46, 4, 46))
    for step in range(7):
        blocks(painter, "#2a2646", (3 + step * 2, -48 - step * 2, 28 - 4 * step, 2))
    blocks(painter, "#2a2646", (0, -26, 34, 2), (8, -60, 4, 12))
    blocks(painter, "#262432", (9, -40, 6, 7), (4, -18, 5, 7), (25, -18, 5, 7))
    blocks(painter, "#262432", (13, -14, 8, 14))
    blocks(painter, "#f6c844", LIT_WINDOW, (19, -7, 1, 1))
    blocks(painter, "#d9f0ea", (21, -38, 3, 5))  # somebody's in


DRAWINGS = [
    draw_kettle_steps,
    draw_lighthouse,
    draw_orchard,
    draw_launderette,
    draw_volcano,
    draw_whale_stop,
    draw_observatory,
    draw_lit_window,
]
