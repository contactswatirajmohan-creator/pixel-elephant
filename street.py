"""Draws the street with the shops. It takes the place of the land on your map."""

import random

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import coins
import reading
import light
import sun
from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    GROUND,
    LABELS,
    TICK,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)
from outdoors import GO_UP, ViewButton
from pixels import draw_thing
from shop_art import WRAPPED
from shop_things import SHOPS, THINGS, small_picture

HOME = 61  # how much of the street is his house
SHOP = 54  # how wide a shop is, with the gap after it
WALL = 48  # and without the gap
# The sky, from the top down, and the roofs far away
SKIES = {
    sun.DAY: "#8cc4e0 #98cbe3 #a5d2e6 #b2d9e9 #bfe0ec #cde6ee #dcedf0".split(),
    sun.GLOW: "#8a6f9e #a07ba0 #b98a9f #d09a9a #e2ab95 #efbd96 #f6cf9f".split(),
    sun.NIGHT: "#2b2a4f #3a3464 #524478 #72568a #98698f #c08890 #e0ab92".split(),
}
ROOFS = {sun.DAY: "#9fb0cc", sun.GLOW: "#8f6f92", sun.NIGHT: "#5b4a78"}
LAMPLIGHT, DAYLIGHT = "#f6d98a", "#c4e2ea"  # what you see in a window
BULBS = ["#f6c844", "#e8b0b8", "#9fd3c7", "#fdf8ec"]
PLANT_SPOTS = [0, 13, 38, 50]  # beside his front door
CORNER = 280  # past the last shop is the way to the park
DOORWAY = 7  # how many pictures it takes to go in

# For each shop: the wall, its shady side, the two colours of the awning
LOOKS = {
    "treats": ("#a8707a", "#8a5562", "#c8505a", "#fdf8ec"),
    "plants": ("#5f8a78", "#4a7062", "#3f7a56", "#d9ecd4"),
    "clothes": ("#6f619a", "#584b80", "#5a3f8a", "#d8caf0"),
    "jewels": ("#3f6f78", "#315a62", "#2b2a4f", "#a9e0e0"),
}


class Street(Land):
    """Like the land, but with shops on it. Click a shop to walk there."""

    picked_shop = Signal(str)
    went_in = Signal()
    stride = 4  # the street is long, and you are waiting

    def __init__(self):
        super().__init__()
        self.shop = "treats"
        self.has_gift = False
        self.going_in = 0  # how far through the door he is
        self.button = ViewButton(GO_UP, self)

    def show_street(self, shop):
        """Draw it again: there may be a new plant, or a present on the step."""
        self.shop = shop
        self.has_gift = coins.has_gift()
        self.beside_him = coins.treat_of_the_day() or reading.reading_now()
        self.background = self.draw_background()
        self.update()

    def spot_of(self, shop):
        names = list(SHOPS)
        if shop == "park":
            return CORNER
        if shop not in names:
            return 18  # his own front door
        return HOME + names.index(shop) * SHOP + 8

    def walk_to(self, shop):
        self.going_in = 0
        super().walk_to(shop)

    def go_in(self):
        """The door opens, he goes in, and the door shuts."""
        if not self.going_in:
            self.going_in = 1
            self.timer.start(TICK)

    def next_picture(self):
        if self.going_in:
            self.going_in += 1
        super().next_picture()
        if self.going_in > DOORWAY:
            self.going_in = 0
            self.went_in.emit()

    def is_busy(self):
        return super().is_busy() or bool(self.going_in)

    def hideEvent(self, event):
        self.going_in = 0
        super().hideEvent(event)

    def draw_him(self, painter):
        """In the doorway there's less of him in every picture."""
        if not self.going_in:
            super().draw_him(painter)
            return
        blocks(painter, "#3e3c4e", (24, GROUND - 27, 14, 27), (26, GROUND - 29, 10, 2))
        blocks(painter, "#f6d98a", (25, GROUND - 26, 12, 26), (27, GROUND - 28, 8, 2))
        painter.save()
        painter.setOpacity(max(0, 1 - self.going_in / DOORWAY))
        painter.translate(0, -self.going_in // 2)
        super().draw_him(painter)
        painter.restore()

    def mousePressEvent(self, event):
        x = event.position().x() / ZOOM
        number = int(x - HOME) // SHOP
        if x >= HOME and number < len(SHOPS):
            self.picked_shop.emit(list(SHOPS)[number])
        elif x < HOME:
            self.picked_shop.emit("home")

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        sky = sun.sky_now()
        for number, colour in enumerate(SKIES[sky]):
            painter.fillRect(0, number * 11, ACROSS, 12, QColor(colour))
        dice = random.Random(12)  # the same "random" stars every time
        for _ in range(40):
            spot = (dice.randrange(ACROSS), dice.randrange(34))
            if sky == sun.NIGHT:
                painter.fillRect(*spot, 1, 1, CREAM)
        for x in range(0, ACROSS, 9):  # roofs, far away
            tall = dice.randrange(28, 46)
            painter.fillRect(x, GROUND - tall, 9, tall, QColor(ROOFS[sky]))
            if dice.random() < 0.6 and sky != sun.DAY:
                painter.fillRect(x + 3, GROUND - tall + 4, 2, 2, YELLOW)

        painter.translate(0, GROUND)
        in_windows = DAYLIGHT if sky == sun.DAY else LAMPLIGHT
        draw_home(painter, in_windows)
        for number, shop in enumerate(SHOPS):
            painter.save()
            painter.translate(HOME + number * SHOP, 0)
            draw_shop(painter, shop, in_windows)
            painter.restore()
        draw_lights(painter)

        edge = QColor(light.on_land()["road edge"])
        painter.fillRect(0, 0, ACROSS, DOWN, edge)
        painter.fillRect(0, 1, ACROSS, DOWN, QColor(light.on_land()["road"]))
        for row in range(4):  # cobbles
            for x in range(row % 2 * 5, ACROSS, 10):
                painter.fillRect(x, 5 + row * 5, 4, 1, edge)
        self.draw_plants(painter)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_plants(self, painter):
        for place, plant in zip(PLANT_SPOTS, coins.plants()):
            painter.save()
            painter.translate(place, -14)
            draw_thing(painter, THINGS[plant]["picture"], 1)
            painter.restore()

    def draw_snow(self, painter):
        """No snow here. But there may be a present, or what you gave him."""
        if self.has_gift:
            painter.save()
            painter.translate(1, GROUND - 8)
            draw_thing(painter, WRAPPED, 1)
            painter.restore()
        if self.beside_him and not self.is_walking():
            painter.save()
            painter.translate(self.he_is_at + 29, GROUND - 10)
            draw_thing(painter, THINGS[self.beside_him]["picture"], 1)
            painter.restore()

    def draw_fog(self, painter):
        """There is never any fog in this street."""

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        signs = {"home": "Home", **{name: s["name"] for name, s in SHOPS.items()}}
        left = 0
        for name, words in signs.items():
            wide = (HOME if name == "home" else SHOP) * ZOOM
            wide = min(wide, self.width() - left)
            box = QRect(left, top, wide, LABELS)
            if name == self.shop:  # you are here
                painter.fillRect(box.adjusted(6, 2, -6, -2), YELLOW)
            painter.setPen(DARK if name == self.shop else CREAM)
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, words)
            left += wide


# --- The buildings. Each one stands on the ground: up is a minus number. ---


def draw_home(painter, in_windows):
    """His house. The door is the shape of him."""
    blocks(painter, "#8d93ad", (3, -46, 58, 46))
    blocks(painter, "#737993", (55, -46, 6, 46))
    for step in range(8):  # a roof made of steps
        blocks(painter, "#4b4270", (step * 3, -48 - step * 2, 64 - step * 6, 2))
    blocks(painter, "#5a4f80", (45, -66, 6, 14))
    blocks(painter, "#3e3c4e", (22, -28, 18, 28), (24, -31, 14, 3))
    blocks(painter, "#c99b6b", (24, -27, 14, 27), (26, -29, 10, 2))
    blocks(painter, "#8a6444", (30, -27, 2, 27))
    blocks(painter, "#f6c844", (34, -14, 2, 2))
    for x in (7, 45):
        blocks(painter, "#3e3c4e", (x, -38, 11, 13))
        blocks(painter, in_windows, (x + 1, -37, 9, 11))
        blocks(painter, "#3e3c4e", (x + 5, -37, 1, 11), (x + 1, -32, 9, 1))


def draw_shop(painter, shop, in_windows):
    wall, shade, dark, light = LOOKS[shop]
    blocks(painter, wall, (0, -50, WALL, 50))
    blocks(painter, shade, (WALL - 4, -50, 4, 50))
    blocks(painter, "#3e3c4e", (-1, -53, WALL + 2, 3))
    blocks(painter, "#3e3c4e", (3, -26, 26, 22))  # the window, and what's in it
    blocks(painter, "#f6d98a", (4, -25, 24, 20))
    in_window = [t for t in THINGS.values() if t["shop"] == shop]
    if shop == "clothes":
        for place, thing in enumerate([t for t in in_window if "hat" in t][2:4]):
            painter.save()
            painter.translate(4 + place * 12, -18 + place * 5)
            draw_thing(painter, thing["hat"], 1)
            painter.restore()
        blocks(painter, "#8a6444", (4, -12, 12, 1), (16, -7, 12, 1))
    else:
        painter.save()
        if shop == "jewels":  # the crown, on a cushion
            blocks(painter, "#7a5aa8", (8, -10, 16, 4))
            painter.translate(10, -17)
            draw_thing(painter, small_picture(in_window[-1]), 1)
        else:
            painter.translate(8, -22)
            draw_thing(painter, in_window[2]["picture"], 1)
        painter.restore()
    blocks(painter, "#3e3c4e", (32, -28, 13, 28))
    blocks(painter, dark, (33, -27, 11, 27))
    blocks(painter, in_windows, (35, -24, 7, 9))
    blocks(painter, "#f6c844", (41, -12, 2, 2))
    for stripe in range(8):  # the awning
        colour = dark if stripe % 2 else light
        blocks(painter, colour, (stripe * 6, -38, 6, 8), (stripe * 6 + 1, -30, 4, 1))
    blocks(painter, "#3e3c4e", (0, -39, WALL, 1))
    blocks(painter, light, (8, -48, WALL - 16, 7))
    for letter in range(6):  # writing, from this far away
        blocks(painter, dark, (12 + letter * 4, -46, 3, 3))


def draw_lights(painter):
    """Small coloured lights, on a wire from roof to roof."""
    for x in range(HOME - 8, ACROSS):
        place = (x - HOME) % SHOP
        sag = -57 + round(6 * (1 - ((place - SHOP / 2) / (SHOP / 2)) ** 2))
        painter.fillRect(x, sag, 1, 1, DARK)
        if x % 7 == 0:
            blocks(painter, BULBS[x // 7 % len(BULBS)], (x, sag + 1, 2, 2))
