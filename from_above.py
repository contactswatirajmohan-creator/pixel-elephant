"""Draws everything outdoors from above: his house, the shops, and the park.

One path joins all of it. The path is a list of corners, and which corners are joined.
To walk somewhere, he looks for the shortest way through them, like a map on a phone.
"""

import math

from PySide6.QtCore import QRect, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import coins
import park
import sun
from land import CREAM, TICK, WALK, YELLOW, blocks
from outdoors import COME_DOWN, TALL, WIDE, ZOOM, Outdoors
from park_drawings import (
    PLAYING,
    draw_bicycle,
    draw_thing_in_park,
    mix,
    place,
    put_him,
)
from park_friends import FRIENDS
from park_map import draw_hearts
from shop_things import SHOPS
from street import DOORWAY, LOOKS

SIZE = 0.75  # how big everyone is, seen from up here

# Corners of the path. A shop has one at its door, and one on the lane in front of it.
CORNERS = {
    "home": (38, 72),
    "by home": (40, 92),
    "bend": (66, 98),
    "gate": (258, 92),
    "up left": (268, 64),
    "owl": (284, 64),
    "giraffe": (320, 64),
    "cheetah": (338, 64),
    "pond": (372, 64),
    "up right": (392, 72),
    "right": (396, 96),
    "down right": (386, 120),
    "slide": (362, 122),
    "monkey": (331, 122),
    "swing": (290, 122),
    "down left": (270, 116),
}
SHOP_AT = {shop: 90 + number * 38 for number, shop in enumerate(SHOPS)}
for shop, middle in SHOP_AT.items():
    CORNERS[shop] = (middle, 76)
    CORNERS[f"by {shop}"] = (middle, 90 + list(SHOP_AT).index(shop) % 2 * 4)
LANE = ["by home", "bend", *(f"by {shop}" for shop in SHOPS), "gate"]
LOOP = ["gate", "up left", "owl", "giraffe", "cheetah", "pond", "up right", "right"]
LOOP += ["down right", "slide", "monkey", "swing", "down left", "gate"]
JOINED = [("home", "by home"), *((shop, f"by {shop}") for shop in SHOPS)]
JOINED += [*zip(LANE, LANE[1:]), *zip(LOOP, LOOP[1:])]

# Everyone in the park, and the corner of the path where he stops for them
PLACES = {
    "owl": (282, 41),
    "giraffe": (311, 58),
    "cheetah": (357, 53),
    "tortoise": (346, 138),
    "monkey": (331, 107),
    "duck": (379, 41),
    "frog": (397, 49),
    "bench": (349, 59),
    "swing": (292, 116),
    "gym": (331, 115),
    "slide": (367, 115),
    "bicycle": (292, 138),
    "chest": (363, 141),
}
STOPS = {"duck": "pond", "frog": "up right", "bench": "cheetah", "gym": "monkey"}
STOPS |= {"tortoise": "monkey", "bicycle": "swing", "out": "gate", "park": "gate"}
STOPS["chest"] = "slide"
STUMPS = [(268, 138), (318, 140), (376, 138), (398, 132)]
TREES = [(12, 118), (30, 138), (58, 122), (84, 136), (116, 120), (142, 138), (172, 122)]
TREES += [(198, 138), (12, 16), (66, 12), (232, 20), (238, 130)]


def far(one, other):
    return math.dist(one, other)


def ways_from(corner):
    for one, other in JOINED:
        if corner == one:
            yield other
        elif corner == other:
            yield one


def next_corners(target):
    """For every corner: how far it is to the target, and which corner comes next."""
    found = {target: (0, None)}
    to_look_at = [target]
    while to_look_at:
        here = min(to_look_at, key=lambda corner: found[corner][0])
        to_look_at.remove(here)
        for corner in ways_from(here):
            total = found[here][0] + far(CORNERS[here], CORNERS[corner])
            if corner not in found or total < found[corner][0]:
                found[corner] = (total, here)
                to_look_at.append(corner)
    return found


class FromAbove(Outdoors):
    """All of it in one picture. Click anywhere, and he walks the whole way."""

    went_in = Signal()
    stride = 5
    spots = PLACES
    size = SIZE
    hint = "Click a shop, a friend or his house, and he'll walk there"

    def __init__(self):
        super().__init__(COME_DOWN)
        self.at = CORNERS["home"]  # where his feet are
        self.between = ("home", "home")  # the two corners he's between
        self.route = []  # the corners he still has to pass
        self.target = "home"
        self.going_in = 0
        self.has_gift = False
        self.other_boxes = {
            "home": QRect(12, 24, 52, 50),
            **{shop: QRect(x - 17, 34, 34, 43) for shop, x in SHOP_AT.items()},
            "park": QRect(252, 8, 160, 140),
        }
        shops = {name: f"{shop['name']}, a shop" for name, shop in SHOPS.items()}
        self.other_names = {"home": "His house", "park": "The park", **shops}
        self.arrived.connect(self.start_doing)

    def show_map(self, chosen):
        """Draw it again. It may have got dark, or there may be a present."""
        self.talked = park.talked_today()
        self.has_gift = coins.has_gift()
        self.chosen = chosen
        self.background = self.draw_background()
        self.update()

    # --- Walking ---

    def corner_of(self, name):
        return STOPS.get(name, name)

    def is_walking(self):
        return bool(self.route)

    def put_him_at(self, name):
        self.target, self.route, self.doing, self.going_in = name, [], None, 0
        corner = self.corner_of(name)
        self.at, self.between = CORNERS[corner], (corner, corner)

    def walk_to(self, name):
        """The shortest way there, from wherever he is now."""
        if name == self.target:
            return
        self.target, self.doing, self.going_in = name, None, 0
        ways = next_corners(self.corner_of(name))

        def whole_way(corner):
            return far(self.at, CORNERS[corner]) + ways[corner][0]

        first = min(self.between, key=whole_way)
        if self.at == CORNERS[first]:
            self.between = (first, first)
        self.route = [first]
        while ways[self.route[-1]][1]:
            self.route.append(ways[self.route[-1]][1])
        self.route = [c for c in self.route if CORNERS[c] != self.at or c != first]
        if not self.route:
            self.start_doing()
        self.timer.start(TICK)

    def go_to(self, name):
        self.chosen = name
        self.walk_to(name)

    def hurry(self):
        """You clicked twice, so he's there already."""
        name = self.target
        self.put_him_at(name)
        self.arrived.emit()

    def celebrate(self):
        self.he_is_at = self.going_to = self.at[0] - 16
        super().celebrate()

    def start_doing(self):
        self.doing = self.target if self.target in PLACES else None
        self.beat = 0

    def take_steps(self):
        """This far along the path, round as many corners as it takes."""
        left = self.stride * (1.6 if self.doing == "bicycle" else 1)
        while left > 0 and self.route:
            corner = CORNERS[self.route[0]]
            gap = far(self.at, corner)
            if corner[0] != self.at[0]:
                self.facing_left = corner[0] < self.at[0]
            if gap <= left:
                self.at = corner
                left -= gap
                reached = self.route.pop(0)
                after = self.route[0] if self.route else reached
                self.between = (reached, after)
            else:
                part = left / gap
                pairs = zip(self.at, corner)
                self.at = tuple(a + (b - a) * part for a, b in pairs)
                left = 0

    def next_picture(self):
        was_walking = self.is_walking()
        if self.doing == "bicycle" and not self.route:  # round and round the park
            start = LOOP.index("swing")
            self.route = [*LOOP[start + 1 :], *LOOP[1 : start + 1]]
        self.take_steps()
        if self.going_in:
            self.going_in += 1
        super().next_picture()
        if was_walking and not self.route and self.doing != "bicycle":
            self.arrived.emit()
        if self.going_in > DOORWAY:
            self.going_in = 0
            self.went_in.emit()

    def is_busy(self):
        is_playing = self.doing in ("swing", "slide", "bicycle")
        return super().is_busy() or is_playing or bool(self.going_in)

    def go_in(self):
        """He gets smaller in the doorway, and then he's in."""
        if not self.going_in:
            self.going_in = 1
            self.timer.start(TICK)

    def hideEvent(self, event):
        self.going_in = 0
        super().hideEvent(event)

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(WIDE, TALL, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        painter.fillRect(0, 0, WIDE, TALL, QColor("#8dbb77"))
        for tuft in range(330):
            spot = (tuft * 53 % WIDE, tuft * 31 % TALL, 2, 1)
            blocks(painter, "#7fae6b", spot)
        blocks(painter, "#7fae6b", (252, 8, 158, 138))
        for flower in range(44):
            x, y = 6 + flower * 67 % 236, 100 + flower * 29 % 46
            petal = ("#e8a0a8", "#fdf3dc", "#f6c844")[flower % 3]
            blocks(painter, petal, (x, y, 2, 2))
        draw_stream(painter)
        for colour, wide in (("#c4ab80", 5), ("#e3d0a8", 4)):  # the edge, then the sand
            for one, other in JOINED:
                draw_way(painter, CORNERS[one], CORNERS[other], colour, wide)
        draw_bridge(painter)
        draw_hedge(painter)
        draw_pond_from_above(painter)
        draw_house(painter)
        for shop, x in SHOP_AT.items():
            draw_shop_from_above(painter, shop, x)
        for x, y in TREES:
            draw_round_tree(painter, x, y)
        draw_round_tree(painter, 272, 36)
        blocks(painter, "#6d5240", (270, 41, 20, 2))  # the owl's branch
        for x, y in STUMPS:
            blocks(painter, "#8a6444", (x - 4, y - 2, 9, 4))
            blocks(painter, "#d9b88a", (x - 4, y - 5, 9, 4))
            blocks(painter, "#b48a5c", (x - 1, y - 4, 3, 2))
        for name in ("bench", "gym", "slide"):
            with place(painter, name, *PLACES[name], SIZE):
                draw_thing_in_park(painter, name, 0)
        self.tint(painter)
        painter.end()
        return QPixmap.fromImage(picture.scaled(WIDE * ZOOM, TALL * ZOOM))

    def tint(self, painter):
        """Evening is a little pink, and night is blue, with the lights on."""
        sky = sun.sky_now()
        if sky == sun.GLOW:
            painter.fillRect(0, 0, WIDE, TALL, QColor(210, 110, 90, 45))
        if sky != sun.NIGHT:
            return
        painter.fillRect(0, 0, WIDE, TALL, QColor(30, 28, 80, 120))
        lights = [(38, 62), *((x, 66) for x in SHOP_AT.values())]
        lights += [CORNERS[c] for c in ("bend", "gate", "pond", "slide", "swing")]
        for x, y in lights:
            for size, see in ((13, 22), (9, 34), (5, 60)):
                glow = QColor(255, 226, 140, see)
                painter.fillRect(x - size, y - size, size * 2, size * 2, glow)

    def draw_snow(self, painter):
        """Everyone in the park. The ones further up come first."""
        beat = self.beat // 2 if self.is_busy() else self.beat
        moving = [*FRIENDS, "swing", "bicycle", "chest"]
        for name in sorted(moving, key=lambda name: PLACES[name][1]):
            with place(painter, name, *PLACES[name], SIZE):
                draw_thing_in_park(painter, name, beat, name == self.doing)
        if self.has_gift:
            blocks(painter, "#c8505a", (47, 69, 6, 5))
            blocks(painter, "#f6c844", (49, 69, 2, 5), (48, 68, 4, 1))

    def draw_him(self, painter):
        if self.doing in PLAYING:
            with place(painter, self.doing, *PLACES[self.doing], SIZE):
                PLAYING[self.doing](painter, self.beat)
        else:
            self.draw_him_on_path(painter)
        if self.doing in ("cheetah", "bench"):
            draw_hearts(painter, 343, 42, self.beat)

    def draw_him_on_path(self, painter):
        x, y = self.at
        moving = self.is_walking()
        frame = WALK[self.beat % len(WALK)] if moving else self.resting()
        size = SIZE * max(0.1, 1 - self.going_in / DOORWAY)
        painter.save()
        painter.translate(round(x * ZOOM) / ZOOM, round(y * ZOOM) / ZOOM + 1)
        painter.fillRect(-7, -1, 14, 2, QColor(38, 36, 50, 70))  # his shadow
        painter.scale(size, size)
        left = self.facing_left if moving else self.is_on_the_left()
        if self.doing == "bicycle":
            put_him(painter, frame, -16, -35, left)
            draw_bicycle(painter, -17, -17, left, self.beat)
        else:
            put_him(painter, frame, -16, -30, left)
        painter.restore()

    def is_on_the_left(self):
        """Is the friend he's with to the left of him?"""
        return self.doing in PLACES and PLACES[self.doing][0] < self.at[0]

    def draw_labels(self, painter):
        if self.pointed_at in FRIENDS:
            self.draw_friend_tag(painter, self.pointed_at)
        else:
            self.draw_tag(painter, 38, 25, ("Home", CREAM))
        for shop, x in SHOP_AT.items():
            colour = YELLOW if shop == self.chosen else CREAM
            self.draw_tag(painter, x, 35, (SHOPS[shop]["name"], colour))
        super().draw_labels(painter)


# --- The pieces, seen from above ---


def draw_way(painter, one, other, colour, wide):
    """A piece of path: a row of round blobs, close together."""
    steps = max(1, round(far(one, other) / 2))
    for step in range(steps + 1):
        x = round(one[0] + (other[0] - one[0]) * step / steps)
        y = round(one[1] + (other[1] - one[1]) * step / steps)
        blocks(painter, colour, (x - wide, y - wide + 1, wide * 2, wide * 2 - 2))
        blocks(painter, colour, (x - wide + 1, y - wide, wide * 2 - 2, wide * 2))
        if wide < 5 and step % 4 == 2:
            blocks(painter, "#cdb68d", (x - 2, y + x % 3 - 1, 2, 1))


def draw_stream(painter):
    """Between the shops and the park. It comes from the mountains, or a tap."""
    for y in range(TALL):
        x = 226 + round(4 * math.sin(y / 17))
        blocks(painter, "#6f9d62", (x - 1, y, 14, 1))
        blocks(painter, "#6fb3cf", (x, y, 12, 1))
        if y % 9 < 2:
            blocks(painter, "#a9dcea", (x + 3 + y % 5, y, 4, 1))


def draw_bridge(painter):
    y = 87
    blocks(painter, "#6d5240", (221, y - 2, 20, 14))
    for plank in range(9):
        blocks(painter, "#c99b6b", (222 + plank * 2, y, 1, 10))
        blocks(painter, "#b0845a", (223 + plank * 2, y, 1, 10))
    blocks(painter, "#8a6444", (221, y - 2, 20, 2), (221, y + 10, 20, 2))


def draw_hedge(painter):
    """All round the park, with a gap for the gate."""
    pieces = [(x, y) for y in (6, 144) for x in range(252, 410, 6)]
    pieces += [(408, y) for y in range(6, 145, 6)]
    pieces += [(250, y) for y in range(6, 145, 6) if not 80 < y < 104]
    for x, y in pieces:
        blocks(painter, "#3f7a56", (x, y - 1, 6, 7))
        blocks(painter, "#5f9e6e", (x, y - 2, 6, 5))
        blocks(painter, "#78b482", (x + 1, y - 1, 2, 1), (x + 4, y + 1, 1, 1))
    for y in (76, 102):
        blocks(painter, "#8d93ad", (248, y, 8, 7))
        blocks(painter, "#c4c8d7", (248, y - 2, 8, 5))


def draw_pond_from_above(painter):
    for grow, colour in ((2, "#8fb7a0"), (0, "#6fb3cf")):
        for row in range(38):
            half = 20 * math.sqrt(1 - ((row - 18.5) / 19.5) ** 2) + grow
            left = round(388 - half)
            wide = min(408 - left, round(half * 2))
            blocks(painter, colour, (left, 16 + row, wide, 1))
    for x, y in ((380, 22), (394, 30), (374, 36), (386, 50)):
        blocks(painter, "#a9dcea", (x, y, 6, 1))


def draw_house(painter):
    """His house: more roof than you're used to."""
    blocks(painter, "#3e3c4e", (13, 26, 50, 47))
    blocks(painter, "#5a4f80", (14, 27, 48, 30))
    for row in range(5):
        blocks(painter, "#4b4270", (14, 31 + row * 6, 48, 1))
        for tile in range(6):
            x = 16 + tile * 8 + row % 2 * 4
            blocks(painter, "#4b4270", (x, 28 + row * 6, 1, 3))
    blocks(painter, "#6d5fa0", (14, 27, 48, 2))
    blocks(painter, "#3e3c4e", (48, 22, 8, 12))
    blocks(painter, "#8d93ad", (49, 23, 6, 9), (14, 57, 48, 15))
    blocks(painter, "#262432", (50, 24, 4, 4))
    blocks(painter, "#3e3c4e", (32, 59, 12, 13))
    blocks(painter, "#c99b6b", (33, 60, 10, 12))
    blocks(painter, "#f6c844", (40, 66, 1, 2))
    for x in (18, 50):
        blocks(painter, "#3e3c4e", (x, 60, 9, 8))
        blocks(painter, "#f6d98a", (x + 1, 61, 3, 6), (x + 5, 61, 3, 6))
    for number in range(4):  # a vegetable patch
        x = 5 + number * 7
        blocks(painter, "#8a6444", (x, 78, 5, 10))
        blocks(painter, "#5f9e6e", (x + 1, 79, 3, 2), (x + 1, 84, 3, 2))


def draw_shop_from_above(painter, shop, x):
    wall, shade, dark, light = LOOKS[shop]
    left = x - 16
    blocks(painter, "#3e3c4e", (left - 1, 35, 34, 42))
    blocks(painter, wall, (left, 36, 32, 40))
    blocks(painter, shade, (left, 36, 32, 22))
    blocks(painter, mix(shade, "#ffffff", 0.2), (left, 36, 32, 2), (left, 36, 2, 22))
    for row in range(3):
        blocks(painter, mix(shade, "#262432", 0.2), (left, 42 + row * 6, 32, 1))
    for stripe in range(8):  # the awning
        colour = dark if stripe % 2 else light
        tall = 8 if stripe % 2 else 7
        blocks(painter, colour, (left + stripe * 4, 56, 4, tall))
    blocks(painter, "#3e3c4e", (left + 2, 66, 11, 8), (x - 3, 65, 8, 11))
    blocks(painter, "#f6d98a", (left + 3, 67, 9, 6))
    blocks(painter, dark, (x - 2, 66, 6, 10))
    blocks(painter, light, (left + 23, 68, 7, 6))
    blocks(painter, dark, (left + 24, 70, 5, 1), (left + 24, 72, 3, 1))


def draw_round_tree(painter, x, y):
    """From above, a tree is mostly a circle."""
    painter.fillRect(x - 9, y + 5, 20, 5, QColor(38, 36, 50, 50))
    for grow, colour in ((10, "#4a8059"), (9, "#5f9e6e")):
        for row in range(-grow, grow + 1):
            half = round(math.sqrt(grow * grow - row * row))
            blocks(painter, colour, (x - half, y + row, half * 2, 1))
    for left, top in ((-4, -6), (2, -3), (-6, 0), (0, 3), (4, 2)):
        blocks(painter, "#78b482", (x + left, y + top, 4, 2))
