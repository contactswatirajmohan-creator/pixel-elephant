"""Draws the inside of his house. It takes the place of the land on your map."""

from PySide6.QtCore import QPoint, QRect, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import coins
import diary
import house
from bedtime import draw_in_bed
from elephant_art import QUILT
from house import CORNERS, HIS_OWN
from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    HERO,
    LABELS,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)
from pixels import WEARING, draw_elephant, draw_thing
from shop_things import THINGS, small_picture
from your_books import on_the_shelf, picture_of

FLOOR = 77  # where the wall stops
WALL, STRIPE = "#e9d6bd", "#e2cbae"
WOOD, DARK_WOOD, EDGE = "#a8794f", "#8a6444", "#3e3c4e"
BUMBLEBEE = {"y": "#f6c844", "b": "#262432"}
FLAMES = [(3, 5, 9), (5, 8, 4), (4, 9, 6)]  # three heights, and they take turns
HATS_ACROSS = 3
JEWELS_ACROSS = 3
SOUVENIRS_ACROSS = 4
BOOKS_ACROSS = 8
BOOKS = 2 * BOOKS_ACROSS  # how many of yours there's room for

BED = ("bed", "his", "bed")
ZS = [(8, 47, 3), (12, 41, 4), (17, 37, 5)]  # from the left, the top, and how wide
NOTE = ("bed", "note", "")  # what you want from life, on the wall by his bed
NOTE_SPOT = QRect(31, 34, 12, 11)
IN_BED = (7, 38)  # where his picture goes: from the left, and from the top
YOUR_SHELVES = ("books", "yours", None)  # what you click when there's no book there


def sky_now():
    """What's outside his window: the colour at the top, and lower down."""
    hour = diary.now().hour
    if 8 <= hour < 16:
        return "#8cc4e0", "#cfe8ee"
    if 6 <= hour < 8 or 16 <= hour < 18:
        return "#b0809c", "#f0b98d"
    return "#262345", "#453a68"


def spot_for(corner, number):
    """Where the next thing in a corner goes: left, top, wide and tall."""
    if corner == "books":
        return 50 + number % BOOKS_ACROSS * 4, 18 + number // BOOKS_ACROSS * 21, 4, 17
    if corner == "clothes":  # scarves have a rail of their own, further down
        x = 86 + number % HATS_ACROSS * 15
        return x, 14 + number // HATS_ACROSS * 13, 14, 12
    if corner == "jewels":
        row, place = divmod(number, JEWELS_ACROSS)
        return 135 + place * 12, 20 + row * 14, 12, 13
    if corner == "souvenirs":
        across = number % SOUVENIRS_ACROSS * 17
        return 175 + across, 8 + number // SOUVENIRS_ACROSS * 20, 16, 16
    return 243 + number % 2 * 16, 9 + number // 2 * 22, 16, 16


class House(Land):
    """Like the land, but indoors. Click something to hear about it."""

    picked_thing = Signal(tuple)
    stride = 4
    stands_at = 97  # he stands in front of his furniture

    def __init__(self):
        super().__init__()
        self.chosen_thing = None
        self.is_bedtime = False  # have you sent him to bed?
        self.boxes = []  # what you can click: the box, and the thing in it

    def show_house(self, thing):
        """Draw it again, because there may be something new in it."""
        self.chosen_thing = thing
        corner = thing[0]
        if thing != BED:
            self.is_bedtime = False  # there's something to look at, so he's up
        if self.isHidden():
            self.put_him_at(corner)
        elif self.going_to != self.spot_of(corner):
            self.walk_to(corner)
        self.background = self.draw_background()
        self.update()

    def spot_of(self, corner):
        """In front of that corner, or beside the glass case, so you can see in it."""
        _, left, wide = CORNERS.get(corner, CORNERS["bed"])
        if corner == "jewels":
            return left + wide - 4
        return max(2, min(left + (wide - HERO) // 2, ACROSS - HERO - 2))

    def thing_at(self, x, y):
        spot = QPoint(int(x), int(y))
        for box, thing in reversed(self.boxes):  # the last one drawn is in front
            if box.contains(spot):
                return thing
        for name, (_, left, wide) in CORNERS.items():
            if left <= x < left + wide:
                return next(thing for thing in house.everything() if thing[0] == name)
        return None

    def mousePressEvent(self, event):
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        thing = self.thing_at(x, y)
        if thing:
            self.picked_thing.emit(thing)

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        painter.fillRect(0, 0, ACROSS, FLOOR, QColor(WALL))
        for x in range(0, ACROSS, 8):
            painter.fillRect(x, 0, 3, FLOOR, QColor(STRIPE))
        blocks(painter, "#fdf8ec", (0, 0, ACROSS, 3), (0, FLOOR - 3, ACROSS, 3))
        blocks(painter, WOOD, (0, FLOOR, ACROSS, DOWN))
        blocks(painter, DARK_WOOD, (0, FLOOR, ACROSS, 1))
        for row in range(3):  # floorboards
            blocks(painter, DARK_WOOD, (0, FLOOR + 6 + row * 7, ACROSS, 1))
            for x in range(row * 23, ACROSS, 61):
                blocks(painter, DARK_WOOD, (x, FLOOR + row * 7, 1, 6))
        blocks(painter, "#5a3f8a", (92, 87, 112, 10), (88, 89, 120, 6))  # a rug
        blocks(painter, "#b9a2dc", (94, 88, 108, 1), (94, 95, 108, 1))
        for x in range(98, 200, 9):
            blocks(painter, "#f6c844", (x, 91, 3, 2))
        self.boxes = [
            (QRect(*thing["at"]), (thing["corner"], "his", name))
            for name, thing in HIS_OWN.items()
        ]
        draw_bedroom(painter)
        self.boxes.append((NOTE_SPOT, NOTE))
        draw_bookcase(painter)
        draw_hooks(painter)
        draw_case(painter)
        draw_shelves(painter)
        self.put_things_out(painter)
        if self.chosen_thing:
            self.point_at(painter)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def put_things_out(self, painter):
        """Everything he has been given, each in its own place."""
        for number, thing in enumerate(house.souvenirs()):
            picture = thing["picture"]
            self.put_out(painter, "souvenirs", "souvenir", number, picture, number)
        for corner, names in house.from_you().items():
            scarves = [name for name in names if "scarf" in THINGS[name]]
            books = [name for name in names if house.is_book(name)]
            others = [name for name in names if name not in scarves + books]
            for number, name in enumerate(others):
                picture = small_picture(THINGS[name])
                self.put_out(painter, corner, "from you", name, picture, number)
            for number, name in enumerate(books):
                self.put_his_book(painter, name, number, len(books))
            for number, name in enumerate(scarves):
                box = QRect(101 + number * 10, 45, 8, 22)
                self.boxes.append((box, (corner, "from you", name)))
                if not coins.is_wearing(name):
                    draw_scarf(painter, box.x(), THINGS[name]["scarf"])
        if any("scarf" in THINGS[n] for n in coins.read()["wearing"].values()):
            draw_scarf(painter, 90, BUMBLEBEE)
        self.boxes.append((QRect(49, 17, 32, 39), YOUR_SHELVES))
        for number, book in enumerate(on_the_shelf()[-BOOKS:]):
            self.put_your_book(painter, book, number)

    def put_out(self, painter, corner, kind, name, picture, number):
        left, top, wide, tall = spot_for(corner, number)
        self.boxes.append((QRect(left, top, wide, tall), (corner, kind, name)))
        if kind == "from you" and coins.is_wearing(name):
            return  # it's on him, so its place is empty
        painter.save()
        across = left + (wide - len(picture[0])) // 2
        painter.translate(across, top + tall - len(picture))
        draw_thing(painter, picture, 1)
        painter.restore()

    def put_his_book(self, painter, name, number, total):
        """One that you gave him. He's reading it in bed, or it's under the bed."""
        picture = THINGS[name]["picture"]
        if house.is_reading(name):
            box = QRect(26, 45, 16, 14)
            painter.save()
            painter.translate(box.topLeft())
            draw_thing(painter, picture[:14], 1)
            painter.restore()
        else:
            wide = min(5, 34 // total)
            box = QRect(7 + number * wide, 73, wide, 6)
            painter.save()
            painter.translate(box.topLeft())
            cover = picture[1][3] * (wide - 1) + "o"
            draw_thing(painter, ["o" * wide, *[cover] * 5], 1)
            painter.restore()
        self.boxes.append((box, ("bed", "from you", name)))

    def put_your_book(self, painter, book, number):
        """One that you've read. Only the spine shows, and they aren't all as tall."""
        left, top, wide, tall = spot_for("books", number)
        shorter = book["number"] * 5 % 4
        front, spine = picture_of(book)[1][3], picture_of(book)[1][2]
        painter.save()
        painter.translate(left, top + shorter)
        draw_thing(painter, [f"o{front * 2}o"] * (tall - shorter), 1)
        draw_thing(painter, ["oooo", "....", "....", "....", f".{spine * 2}."], 1)
        painter.restore()
        box = QRect(left, top, wide, tall)
        self.boxes.append((box, ("books", "yours", book["id"])))

    def point_at(self, painter):
        """Four yellow corners around the thing you're looking at."""
        found = [box for box, thing in self.boxes if thing == self.chosen_thing]
        if not found:
            return
        box = found[0].adjusted(-1, -1, 1, 1)
        for x, way in ((box.left(), 1), (box.right(), -1)):
            for y, up in ((box.top(), 1), (box.bottom(), -1)):
                painter.fillRect(min(x, x + 3 * way), y, 4, 1, QColor("#d9553f"))
                painter.fillRect(x, min(y, y + 3 * up), 1, 4, QColor("#d9553f"))

    def is_in_bed(self):
        return self.is_bedtime and not self.is_walking()

    def draw_him(self, painter):
        """In bed he lies the other way round, with his head on the pillow."""
        if not self.is_in_bed():
            super().draw_him(painter)
            return
        breath = self.beat // 5 % 2
        painter.save()
        painter.translate(*IN_BED)
        frame = f"nap in bed {breath + 1}"
        draw_in_bed(painter, frame, 1, mirrored=True, wearing=WEARING)
        painter.restore()
        blocks(painter, EDGE, (41, 58, 3, 19))  # the end of the bed is in front
        for number in range(self.beat // 4 % 4):  # up to three Zs, one by one
            x, y, wide = ZS[number]
            blocks(painter, "#7a5aa8", (x, y, wide, 1), (x, y + wide - 1, wide, 1))
            for step in range(wide):
                blocks(painter, "#7a5aa8", (x + wide - 1 - step, y + step, 1, 1))

    def draw_snow(self, painter):
        """No snow indoors. There's a fire, though."""
        heights = FLAMES[self.beat % len(FLAMES)]
        for place, tall in enumerate(heights):
            left = 201 + place * 5
            blocks(painter, "#d9553f", (left, 73 - tall, 5, tall))
            blocks(painter, "#f6c844", (left + 1, 73 - tall // 2, 3, tall // 2))

    def draw_fog(self, painter):
        """He's asked the fog to wait outside."""

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        now = self.chosen_thing[0] if self.chosen_thing else None
        for corner, (words, left, wide) in CORNERS.items():
            box = QRect(left * ZOOM, top, wide * ZOOM, LABELS)
            painter.setPen(YELLOW if corner == now else CREAM)
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, words)


# --- The furniture ---


def draw_bedroom(painter):
    high, low = sky_now()
    blocks(painter, "#fdf8ec", (4, 12, 22, 24))
    blocks(painter, high, (6, 14, 18, 11))
    blocks(painter, low, (6, 25, 18, 9))
    if high == "#262345":
        blocks(painter, "#fff3b8", (18, 16, 3, 3), (9, 18, 1, 1), (13, 22, 1, 1))
    blocks(painter, "#fdf8ec", (14, 14, 2, 20), (6, 23, 18, 2))
    blocks(painter, "#c8505a", (2, 10, 26, 3), (2, 13, 4, 21), (24, 13, 4, 21))
    blocks(painter, "#d9a441", (29, 14, 15, 18))  # the stranger's frame
    blocks(painter, "#5f8a78", (31, 16, 11, 14))
    painter.save()
    painter.setClipRect(31, 16, 11, 14)
    painter.translate(16, 14)
    his_scarf = {"y": "#c8505a", "b": "#fdf8ec"}
    draw_elephant(painter, "stand", 1, wearing={"scarf": his_scarf})
    painter.restore()

    left, high = NOTE_SPOT.x(), NOTE_SPOT.y()
    blocks(painter, "#d9a441", (left, high, 12, 11))  # your note, on yellow paper
    blocks(painter, "#f9dd7a", (left, high, 11, 10))
    for row, wide in enumerate((7, 5, 6)):
        blocks(painter, "#8a6444", (left + 2, high + 3 + row * 2, wide, 1))
    blocks(painter, "#c8505a", (left + 5, high - 1, 2, 2))

    blocks(painter, EDGE, (2, 46, 4, 31), (41, 58, 3, 19), (2, 70, 42, 3))
    blocks(painter, WOOD, (3, 47, 2, 29), (42, 59, 1, 17))
    blocks(painter, EDGE, (6, 58, 35, 13))
    blocks(painter, "#fdf8ec", (6, 59, 35, 4), (7, 55, 10, 5))
    for x in range(5):  # a quilt made of squares
        for y in range(2):
            colour = QUILT[(x + y * 2) % len(QUILT)]
            blocks(painter, colour, (16 + x * 5, 61 + y * 5, 5, 5))


def draw_bookcase(painter):
    blocks(painter, EDGE, (47, 14, 36, 63))
    blocks(painter, WOOD, (48, 15, 34, 61))
    blocks(painter, "#5e4433", (49, 17, 32, 18), (49, 38, 32, 18), (49, 59, 32, 16))
    for number in range(7):  # seven beginnings
        left = 50 + number * 4 + (number == 6)
        blocks(painter, "#262432", (left, 62, 4, 13))
        blocks(painter, "#8d93ad", (left + 1, 63, 2, 12))
        blocks(painter, "#f6c844", (left + 1, 65, 2, 1))


def draw_hooks(painter):
    blocks(painter, DARK_WOOD, (86, 11, 44, 2), (86, 42, 44, 2))
    for number in range(6):
        left, top, _, _ = spot_for("clothes", number)
        blocks(painter, EDGE, (left + 7, top + 1, 1, 4), (left + 6, top + 5, 3, 1))


def draw_scarf(painter, left, colours):
    """Hung over the rail, with a fringe."""
    for row in range(5):
        colour = colours["y"] if row % 2 == 0 else colours["b"]
        blocks(painter, colour, (left, 41 + row * 5, 8, 5))
    for x in range(0, 8, 2):
        blocks(painter, colours["y"], (left + x, 66, 1, 2))


def draw_case(painter):
    blocks(painter, EDGE, (134, 16, 38, 61))
    blocks(painter, "#5a3f8a", (135, 17, 36, 59))
    blocks(painter, "#6f55a0", (135, 17, 36, 2))
    for shelf in range(4):
        blocks(painter, "#a9e0e0", (135, 33 + shelf * 14, 36, 1))
    blocks(painter, "#d9a441", (170, 46, 1, 4))


def draw_shelves(painter):
    for shelf in range(2):
        blocks(painter, EDGE, (174, 24 + shelf * 20, 69, 2))
        blocks(painter, WOOD, (174, 24 + shelf * 20, 69, 1))
    blocks(painter, EDGE, (192, 50, 32, 27))
    blocks(painter, "#a8707a", (193, 51, 30, 26))
    for row in range(5):  # bricks
        for x in range(193 + row % 2 * 4, 222, 8):
            blocks(painter, "#8a5562", (x, 55 + row * 5, 7, 1))
    blocks(painter, "#fdf8ec", (190, 48, 36, 3))
    blocks(painter, "#262432", (199, 58, 18, 19))
    blocks(painter, DARK_WOOD, (200, 73, 16, 3))
    for shelf in range(2):  # for the plants
        blocks(painter, DARK_WOOD, (243, 25 + shelf * 22, 32, 2))
    blocks(painter, EDGE, (251, 58, 2, 16), (247, 74, 10, 2), (248, 60, 8, 1))
    blocks(painter, EDGE, (260, 64, 14, 12), (262, 63, 10, 1))
    blocks(painter, "#a3a8bb", (261, 65, 12, 10))
    blocks(painter, "#c99b6b", (264, 60, 6, 4))
    blocks(painter, "#c8505a", (271, 69, 2, 2))
