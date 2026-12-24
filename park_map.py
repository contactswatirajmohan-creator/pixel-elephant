"""Draws the park from the front, and everything that he does in it."""

import math

from PySide6.QtCore import QRect
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import park
import sun
from land import GROUND, WALK, blocks
from outdoors import GO_UP, TALL, WIDE, ZOOM, Outdoors
from park_drawings import (
    PLAYING,
    draw_bicycle,
    draw_lamp,
    draw_thing_in_park,
    draw_tree,
    mix,
    place,
    put_him,
)
from park_friends import FRIENDS, THINGS_TO_DO

PATH = 112  # where the path runs, counted from the top
DEEPER = PATH - GROUND
GATE = 24  # where he stops when he comes in
OUT = -36  # and where he can't be seen any more
BIKE_ENDS = (0, 320)  # how far he rides before he turns round
FEET_ON_BIKE = 49 + DEEPER

# Where everyone stands. To add a friend, give them one of the free tree stumps.
PLACES = {
    "owl": (64, 76),
    "giraffe": (104, PATH),
    "cheetah": (185, PATH - 8),
    "tortoise": (166, 133),
    "monkey": (279, PATH - 11),
    "duck": (367, 131),
    "frog": (398, 137),
    "bench": (174, PATH),
    "swing": (232, PATH),
    "gym": (280, PATH),
    "slide": (326, PATH),
    "bicycle": (238, 141),
    "chest": (49, 142),
}
STUMPS = [(24, 140), (74, 142), (118, 140), (292, 141)]
# Where he stands for each of them, and if he has to look to the left
SPOTS = {
    "owl": (74, True),
    "giraffe": (122, True),
    "cheetah": (143, False),
    "tortoise": (178, True),
    "monkey": (246, False),
    "duck": (316, False),
    "frog": (319, False),
    "bench": (146, False),
    "swing": (215, False),
    "gym": (263, False),
    "slide": (337, True),
    "bicycle": (222, False),
    "chest": (34, False),
}


class Park(Outdoors):
    """Friends, and things to play on, along one path. Click one to walk there."""

    stride = 4
    stands_at = PATH + 3
    spots = PLACES
    other_boxes = {"out": QRect(0, 66, 26, 50)}
    other_names = {"out": "The way out"}

    def __init__(self):
        super().__init__(GO_UP)
        self.is_night = False
        self.arrived.connect(self.start_doing)

    def show_park(self):
        self.talked = park.talked_today()
        self.background = self.draw_background()
        self.update()

    def spot_of(self, name):
        if name in SPOTS:
            return SPOTS[name][0]
        return OUT if name == "out" else GATE

    def go_to(self, name):
        """He gets off whatever he's on, and walks there."""
        if name == self.chosen and self.doing == name:
            return
        self.doing = None
        self.chosen = name
        self.walk_to(name)
        if not self.is_walking():
            self.start_doing()

    def start_doing(self):
        self.doing = self.chosen if self.chosen in SPOTS else None
        self.beat = 0

    def next_picture(self):
        if self.doing == "bicycle":  # to and fro
            if self.he_is_at == self.going_to:
                far = self.he_is_at < sum(BIKE_ENDS) / 2
                self.going_to = BIKE_ENDS[far]
            super().next_picture()
            self.doing = "bicycle"
            return
        super().next_picture()

    def is_busy(self):
        return super().is_busy() or self.doing in ("swing", "slide", "bicycle")

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(WIDE, TALL, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        high, low = sun.sky_now()
        self.is_night = is_night = (high, low) == sun.NIGHT
        painter.fillRect(0, 0, WIDE, TALL, QColor(low))
        for band in range(10):  # the sky changes colour in steps
            blocks(painter, mix(high, low, band / 10), (0, band * 10, WIDE, 10))
        colours = ("#7fae6b", "#6c9a5a", "#9cc3a0", "#b9d6b4")
        if is_night:
            colours = ("#4b7566", "#3f6659", "#3a4a70", "#33406a")
            for star in range(70):
                spot = (star * 71 % WIDE, star * 43 % 79, 1, 1)
                blocks(painter, "#fdf8ec", spot)
        else:
            for x, y, wide in ((58, 22, 30), (190, 12, 22), (286, 30, 34)):
                blocks(painter, "#fdf8ec", (x, y, wide, 4), (x + 6, y - 4, 14, 4))
        grass, dark_grass, hill, far_hill = colours
        for x in range(WIDE):
            tall = 82 + round(8 * math.sin(x / 43 + 1) + 3 * math.sin(x / 13))
            blocks(painter, far_hill, (x, tall, 1, TALL))
            tall = 94 + round(5 * math.sin(x / 31) + 2 * math.sin(x / 9))
            blocks(painter, hill, (x, tall, 1, TALL))
        blocks(painter, grass, (0, PATH - 4, WIDE, TALL))
        for tuft in range(120):
            spot = (tuft * 53 % WIDE, PATH - 2 + tuft * 29 % 40, 2, 1)
            blocks(painter, dark_grass, spot)
        for flower in range(26):
            x, y = 12 + flower * 47 % (WIDE - 90), 126 + flower * 13 % 22
            petal = ("#e8a0a8", "#fdf3dc", "#f6c844")[flower % 3]
            blocks(painter, dark_grass, (x, y + 1, 1, 2))
            blocks(painter, petal, (x - 1, y, 3, 1), (x, y - 1, 1, 1))
        draw_path(painter, "#a99a8c" if is_night else "#dcc9a4")
        draw_pond(painter, is_night)

        painter.save()
        painter.translate(0, DEEPER)
        for x in (50, 208, 362, 396):
            draw_tree(painter, x, is_night)
        blocks(painter, "#6d5240", (50, 45, 26, 3), (72, 43, 4, 2))  # the owl's branch
        for x in (40, 134, 256, 354):
            draw_lamp(painter, x, is_night)
        painter.restore()
        draw_gate(painter)
        for x, y in STUMPS:
            draw_stump(painter, x, y)
        for name in ("bench", "gym", "slide"):
            with place(painter, name, *PLACES[name]):
                draw_thing_in_park(painter, name, 0)
        painter.end()
        return QPixmap.fromImage(picture.scaled(WIDE * ZOOM, TALL * ZOOM))

    def draw_snow(self, painter):
        """Everything behind him that moves."""
        beat = self.beat // 2 if self.is_busy() else self.beat
        for name in ("swing", "owl", "giraffe", "cheetah", "monkey"):
            x, y = PLACES[name]
            with place(painter, name, x, y):
                draw_thing_in_park(painter, name, beat, name == self.doing)
        if self.is_night:
            for fly in range(11):  # fireflies
                x = (fly * 43 + round(5 * math.sin(beat / 6 + fly))) % WIDE
                y = 80 + fly * 17 % 40 + round(2 * math.sin(beat / 4 + fly * 2))
                if (beat + fly * 3) % 8 < 5:
                    blocks(painter, "#fff3b8", (x, y, 1, 1))

    def draw_him(self, painter):
        x = self.he_is_at
        if self.doing in PLAYING:
            with place(painter, self.doing, *PLACES[self.doing]):
                PLAYING[self.doing](painter, self.beat)
        elif self.doing == "bicycle":
            frame = WALK[self.beat % len(WALK)]
            y = FEET_ON_BIKE - self.beat // 2 % 2
            put_him(painter, frame, x, y, self.facing_left)
            draw_bicycle(painter, x - 1, 77 + DEEPER, self.facing_left, self.beat)
        else:
            is_left = SPOTS.get(self.chosen, (0, False))[1]
            frame = self.resting()
            if self.is_walking():
                frame, is_left = WALK[self.beat % len(WALK)], self.facing_left
            put_him(painter, frame, x, self.stands_at - 30, is_left)
        self.draw_in_front(painter)

    def draw_in_front(self, painter):
        """Everyone on this side of the path, and what's in the air."""
        beat = self.beat // 2 if self.is_busy() else self.beat
        for name in ("tortoise", "duck", "frog", "bicycle", "chest"):
            with place(painter, name, *PLACES[name]):
                draw_thing_in_park(painter, name, beat, name == self.doing)
        if self.doing in ("cheetah", "bench"):
            draw_hearts(painter, 152, 78, self.beat)

    def draw_labels(self, painter):
        for who in FRIENDS:
            self.draw_friend_tag(painter, who, is_under=who == "tortoise")
        if self.pointed_at in THINGS_TO_DO:
            box = self.box_of(self.pointed_at)
            words = THINGS_TO_DO[self.pointed_at]["button"]
            tag = (words, QColor("#fdf8ec"))
            self.draw_tag(painter, box.center().x(), box.top(), tag)
        super().draw_labels(painter)


def draw_hearts(painter, x, y, beat):
    """Three of them, going up."""
    for number in range(3):
        high = (beat * 2 + number * 9) % 27
        across = x + number * 5 + round(2 * math.sin(high / 4))
        for left, top, wide in ((1, 0, 1), (3, 0, 1), (0, 1, 5), (1, 2, 3), (2, 3, 1)):
            blocks(painter, "#e8a0a8", (across + left, y - high + top, wide, 1))


def draw_path(painter, colour):
    """Sand, with stones to step on. It ends at the pond."""
    edge, stone = mix(colour, "#3e3c4e", 0.25), mix(colour, "#8d93ad", 0.4)
    blocks(painter, colour, (0, PATH, 366, 8))
    blocks(painter, edge, (0, PATH + 7, 366, 1), (0, PATH - 1, 366, 1))
    for number in range(34):
        x = 3 + number * 11
        blocks(painter, stone, (x, PATH + 2 + number % 2 * 2, 6, 2))


def draw_pond(painter, is_night):
    edge, water, light = ("#8fb7a0", "#6fb3cf", "#a9dcea")
    if is_night:
        edge, water, light = ("#5d8577", "#33547f", "#6f8fb8")
    for grow, colour in ((2, edge), (0, water)):
        for row in range(26):
            inset = round(34 - 34 * math.sqrt(1 - ((row - 12.5) / 13.5) ** 2))
            blocks(painter, colour, (350 + inset - grow, 118 + row, WIDE, 1))
    for x, y in ((362, 138), (382, 124), (374, 141), (404, 122)):
        blocks(painter, light, (x, y, 7, 1))


def draw_gate(painter):
    """The way in, with a sign that nobody reads."""
    stone, light = "#8d93ad", "#a9aec4"
    for x in (2, 20):
        blocks(painter, stone, (x, 72, 5, PATH - 72))
        blocks(painter, light, (x, 72, 2, PATH - 72), (x - 1, 69, 7, 3))
    blocks(painter, "#3e3c4e", (3, 62, 21, 9))
    blocks(painter, "#5f9e6e", (4, 63, 19, 7))
    for letter in range(4):
        blocks(painter, "#fdf8ec", (6 + letter * 4, 65, 3, 3))


def draw_stump(painter, x, y):
    """A free seat, for somebody who hasn't come yet."""
    blocks(painter, "#3e3c4e", (x - 7, y - 7, 14, 8))
    blocks(painter, "#8a6444", (x - 6, y - 5, 12, 5))
    blocks(painter, "#d9b88a", (x - 6, y - 6, 12, 2))
    blocks(painter, "#b48a5c", (x - 2, y - 6, 4, 1))
