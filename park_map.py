"""Draws the park, and everything that he does in it."""

import math

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import park
import park_art
from house_map import sky_now
from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    GROUND,
    HERO,
    LABELS,
    WALK,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)
from park_friends import FRIENDS
from pixels import draw_elephant, draw_rows

EDGE = "#3e3c4e"
WOOD = "#c99b6b"
GATE = 246  # where he stops when he comes in
OUT = 280  # and where he can't be seen any more

# For each friend: where he stands to talk, and if he has to look to the left
SPOTS = {
    "duck": (36, True),
    "giraffe": (66, True),
    "cheetah": (70, False),
    "tortoise": (151, True),
    "monkey": (155, False),
    "bench": (72, False),
    "swing": (130, False),
    "slide": (237, True),
    "gym": (168, False),
    "bicycle": (212, False),
}
# Where to click. The ones in front come first.
BOXES = [
    ("tortoise", QRect(126, 85, 24, 14)),
    ("bicycle", QRect(212, 81, 34, 18)),
    ("duck", QRect(0, 78, 40, 20)),
    ("giraffe", QRect(38, 24, 30, 58)),
    ("cheetah", QRect(99, 50, 26, 30)),
    ("bench", QRect(74, 60, 25, 21)),
    ("swing", QRect(126, 18, 40, 63)),
    ("monkey", QRect(174, 46, 22, 26)),
    ("gym", QRect(167, 38, 35, 43)),
    ("slide", QRect(204, 30, 48, 51)),
    ("out", QRect(253, 20, 23, 80)),
]
NAME_AT = {"duck": 19, "giraffe": 56, "cheetah": 107, "tortoise": 146, "monkey": 185}

ROUND_TRIP = 30  # how many pictures it takes to go up the ladder and down the slide
BIKE_ENDS = (4, 232)  # how far he rides before he turns round


class Park(Land):
    """Like the land, but with friends in it. Click one, or something to play on."""

    picked = Signal(str)
    stride = 3

    def __init__(self):
        super().__init__()
        self.chosen = None
        self.doing = None  # what he's playing on
        self.talked = []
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

    def is_playing(self):
        return self.doing in ("swing", "slide", "bicycle")

    def next_picture(self):
        if self.doing == "bicycle":  # to and fro
            if self.he_is_at == self.going_to:
                far = self.he_is_at < sum(BIKE_ENDS) / 2
                self.going_to = BIKE_ENDS[far]
            doing = self.doing
            super().next_picture()
            self.doing = doing
            return
        super().next_picture()

    def is_busy(self):
        return super().is_busy() or self.is_playing()

    def thing_at(self, event):
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        if y >= DOWN:  # the names, under the picture
            near = [n for n, middle in NAME_AT.items() if abs(x - middle) < 18]
            return near[0] if near else ("out" if x > 236 else None)
        found = [name for name, box in BOXES if box.contains(int(x), int(y))]
        return found[0] if found else None

    def mouseMoveEvent(self, event):
        if self.thing_at(event):
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        else:
            self.unsetCursor()
        event.ignore()

    def mousePressEvent(self, event):
        thing = self.thing_at(event)
        if thing:
            self.picked.emit(thing)
        else:
            event.ignore()  # so that you can drag the window from here

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        self.high, low = sky_now()
        is_night = self.high == "#262345"
        painter.fillRect(0, 0, ACROSS, DOWN, QColor(low))
        for band in range(8):  # the sky changes colour in steps
            part = band / 8
            blocks(painter, mix(self.high, low, part), (0, band * 9, ACROSS, 9))
        grass, dark_grass, hill = ("#7fae6b", "#6c9a5a", "#9cc3a0")
        if is_night:
            grass, dark_grass, hill = ("#4b7566", "#3f6659", "#3a4a70")
            for star in range(46):
                spot = (star * 71 % ACROSS, star * 37 % 48, 1, 1)
                blocks(painter, "#fdf8ec", spot)
        for x in range(ACROSS):
            tall = 62 + round(5 * math.sin(x / 31) + 2 * math.sin(x / 9))
            blocks(painter, hill, (x, tall, 1, DOWN))
        blocks(painter, grass, (0, GROUND - 4, ACROSS, DOWN))
        for tuft in range(70):
            spot = (tuft * 53 % ACROSS, GROUND - 2 + tuft * 29 % 22, 2, 1)
            blocks(painter, dark_grass, spot)
        path = "#a99a8c" if is_night else "#dcc9a4"
        blocks(painter, path, (34, GROUND, ACROSS, 6))
        blocks(painter, mix(path, "#3e3c4e", 0.25), (34, GROUND + 5, ACROSS, 1))

        for x in (20, 206):
            draw_tree(painter, x, is_night)
        for x in (70, 123, 204):
            draw_lamp(painter, x, is_night)
        draw_pond(painter, is_night)
        draw_giraffe(painter)
        draw_bench(painter)
        draw_swing_frame(painter)
        draw_gym(painter)
        draw_slide(painter)
        draw_gate(painter)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_snow(self, painter):
        """Everything behind him that moves."""
        beat = self.beat // 2 if self.is_busy() else self.beat
        cheetah = park_art.CHEETAH_BLINKS if beat % 9 == 0 else park_art.CHEETAH
        put(painter, park_art.TAILS[beat // 3 % 2], 119, 64)
        put(painter, cheetah, 101, 50)

        sway = round(1.5 * math.sin(beat / 2))
        for arm, bar in ((175, 178), (191, 188)):  # it's holding on to the bars
            for up in range(9):
                x = arm + sway + round((bar - arm - sway) * up / 8)
                blocks(painter, "#3e3c4e", (x - 1, 58 - up, 4, 1))
                blocks(painter, "#8a5c44", (x, 58 - up, 2, 1))
        put(painter, park_art.MONKEY, 175 + sway, 49)
        blink = beat % 13 == 0
        blocks(painter, "#d9a35c" if blink else "#262432", (42, 30, 1, 2))

        put(painter, park_art.DUCK, 12 + round(3 * math.sin(beat / 5)), 78 + beat % 2)
        if self.doing != "swing":
            draw_seat(painter, 0)
        if self.high == "#262345":
            for fly in range(7):  # fireflies
                x = (fly * 43 + round(5 * math.sin(beat / 6 + fly))) % ACROSS
                y = 52 + fly * 17 % 26 + round(2 * math.sin(beat / 4 + fly * 2))
                if (beat + fly * 3) % 8 < 5:
                    blocks(painter, "#fff3b8", (x, y, 1, 1))

    def draw_him(self, painter):
        if self.doing == "swing":
            self.draw_swinging(painter)
        elif self.doing == "slide":
            self.draw_sliding(painter)
        elif self.doing == "bicycle":
            self.draw_riding(painter)
        elif self.doing == "bench":
            frame = "sit blink" if self.beat % 11 == 0 else "sit"
            put_him(painter, frame, self.he_is_at, 44)
        elif self.doing == "gym":  # sitting on the very top
            wobble = round(math.sin(self.beat))
            put_him(painter, "sit", 169 + wobble, 9)
        elif self.is_walking():
            frame = WALK[self.beat % len(WALK)]
            top = self.stands_at - 30
            put_him(painter, frame, self.he_is_at, top, self.facing_left)
        else:
            left = SPOTS.get(self.chosen, (0, True))[1]
            put_him(painter, self.resting(), self.he_is_at, self.stands_at - 30, left)
        self.draw_in_front(painter)

    def draw_swinging(self, painter):
        far = 0.62 * math.sin(self.beat * 0.55)
        x, y = draw_seat(painter, far)
        put_him(painter, "sit", x - HERO // 2, y - 29)
        blocks(painter, WOOD, (x - 9, y, 18, 2))

    def draw_sliding(self, painter):
        now = self.beat % ROUND_TRIP
        if now < 11:  # up the ladder
            frame = WALK[now % len(WALK)]
            put_him(painter, frame, 237 - now // 3, 53 - round(now * 3.1), True)
        elif now < 15:  # a moment to think
            put_him(painter, "sit", 230, 8)
        elif now < 21:  # down
            part = (now - 14) / 6
            put_him(painter, "sit", 230 - round(34 * part), 8 + round(42 * part))
        elif now < 24:  # that was brilliant
            put_him(painter, "sit", 194, 50 - (now == 22) * 3)
        else:  # back round
            part = (now - 23) / 7
            frame = WALK[now % len(WALK)]
            put_him(painter, frame, 194 + round(43 * part), 53)

    def draw_riding(self, painter):
        x = self.he_is_at
        frame = WALK[self.beat % len(WALK)]
        put_him(painter, frame, x, 49 - self.beat // 2 % 2, self.facing_left)
        draw_bicycle(painter, x - 1, 77, self.facing_left, self.beat)

    def draw_in_front(self, painter):
        """The tortoise, the bicycle, and what's in the air."""
        slow = self.beat // 40 % 3  # it does move
        put(painter, park_art.TORTOISE, 126 + slow, 87)
        if self.doing != "bicycle":
            draw_bicycle(painter, 212, 81, False, 0)
        if self.is_walking() and self.doing is None:
            return
        if self.doing in ("cheetah", "bench"):
            for number in range(3):  # hearts, going up
                high = (self.beat * 2 + number * 9) % 27
                x = 92 + number * 5 + round(2 * math.sin(high / 4))
                put(painter, park_art.HEART, x, 46 - high)
        elif self.doing in NAME_AT and self.beat % 8 < 5:
            top = {"duck": 70, "giraffe": 14, "tortoise": 78, "monkey": 40}
            put(painter, park_art.DOTS, NAME_AT[self.doing] - 5, top[self.doing])

    def draw_fog(self, painter):
        """No fog in the park. There's a sign."""

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        middle = Qt.AlignmentFlag.AlignCenter
        for who, at in NAME_AT.items():
            box = QRect((at - 20) * ZOOM, top, 40 * ZOOM, LABELS)
            painter.setPen(YELLOW if who == self.chosen else CREAM)
            painter.drawText(box, middle, FRIENDS[who]["name"])
            if who in self.talked:  # you've had today's fact
                painter.fillRect(box.center().x() - 2, top + 21, 4, 2, YELLOW)
        painter.setPen(CREAM)
        painter.drawText(QRect(236 * ZOOM, top, 40 * ZOOM, LABELS), middle, "Way out")


# --- The pieces. Up is a smaller number. ---


def mix(one, other, part):
    """A colour between these two."""
    one, other = QColor(one), QColor(other)
    pairs = zip(one.getRgb()[:3], other.getRgb()[:3])
    return QColor(*(round(a + (b - a) * part) for a, b in pairs))


def put(painter, rows, x, y, mirrored=False):
    painter.save()
    painter.translate(x, y)
    draw_rows(painter, rows, park_art.COLOURS, 1, mirrored)
    painter.restore()


def put_him(painter, frame, x, y, mirrored=False):
    painter.save()
    painter.translate(x, y)
    draw_elephant(painter, frame, 1, mirrored)
    painter.restore()


def outlined(painter, *parts):
    """Colour some boxes in, with one dark line around all of them together."""
    for _, (x, y, wide, tall) in parts:
        blocks(painter, EDGE, (x - 1, y, wide + 2, tall), (x, y - 1, wide, tall + 2))
    for colour, box in parts:
        blocks(painter, colour, box)


def draw_tree(painter, x, is_night):
    leaf, light = ("#35604f", "#417260") if is_night else ("#5f9e6e", "#78b482")
    blocks(painter, "#6d5240", (x - 2, 44, 5, GROUND - 46))
    for left, top, wide, tall in ((-13, 26, 27, 14), (-9, 20, 19, 8), (-10, 38, 21, 6)):
        blocks(painter, leaf, (x + left, top, wide, tall))
    for left, top in ((-8, 24), (2, 28), (-3, 34), (7, 25), (-10, 31)):
        blocks(painter, light, (x + left, top, 4, 2))


def draw_lamp(painter, x, is_night):
    if is_night:
        for size, see in ((13, 26), (9, 40), (5, 60)):
            glow = QColor(255, 236, 160, see)
            painter.fillRect(x - size, 36 - size, size * 2 + 1, size * 2 + 1, glow)
    blocks(painter, "#3e3c4e", (x, 38, 1, GROUND - 38), (x - 1, GROUND - 2, 3, 2))
    blocks(painter, "#3e3c4e", (x - 2, 32, 5, 1), (x - 1, 38, 3, 1))
    blocks(painter, "#fff3b8" if is_night else "#fdf8ec", (x - 1, 33, 3, 5))


def draw_pond(painter, is_night):
    edge, water, light = ("#8fb7a0", "#6fb3cf", "#a9dcea")
    if is_night:
        edge, water, light = ("#5d8577", "#33547f", "#6f8fb8")
    for grow, colour in ((2, edge), (0, water)):
        for row, inset in enumerate((8, 4, 2, 1, 0, 0, 0, 1, 2, 4, 8)):
            box = (0, 85 + row, 38 - inset + grow, 1)
            blocks(painter, colour, box)
    blocks(painter, light, (4, 88, 6, 1), (24, 91, 8, 1), (10, 94, 5, 1))


def draw_giraffe(painter):
    """It's taller than the lamps. It would like you to know that."""
    coat, spot = "#f0c878", "#b0713c"
    outlined(
        painter,
        (coat, (47, 64, 3, 16)),
        (coat, (52, 64, 3, 15)),
        (coat, (60, 64, 3, 16)),
        (coat, (64, 63, 2, 16)),
        (coat, (47, 54, 19, 11)),
        (coat, (47, 34, 6, 24)),
        (coat, (49, 28, 5, 8)),
        (coat, (40, 28, 12, 7)),
        ("#fdf3dc", (37, 31, 5, 4)),
        (coat, (52, 26, 4, 2)),
    )
    for x in (45, 49):  # the two knobs on its head
        blocks(painter, EDGE, (x, 23, 1, 5), (x - 1, 22, 3, 2))
    blocks(painter, EDGE, (38, 32, 1, 1))
    blocks(painter, EDGE, (66, 55, 2, 1), (67, 56, 1, 7), (66, 62, 3, 3))  # its tail
    blocks(painter, spot, (48, 38, 2, 3), (51, 42, 2, 3), (48, 46, 3, 3))
    blocks(painter, spot, (51, 51, 2, 3), (55, 55, 4, 3), (61, 56, 4, 3))
    blocks(painter, spot, (50, 59, 4, 4), (57, 60, 3, 4), (62, 61, 3, 2))
    blocks(painter, spot, (54, 29, 1, 5))
    for x, top in ((47, 78), (52, 77), (60, 78), (64, 77)):
        blocks(painter, "#6d5240", (x, top, 3, 2))
    blocks(painter, "#e8a0a8", (45, 32, 2, 1))


def draw_bench(painter):
    back = [(WOOD, (76, 56 + row * 5, 48, 3)) for row in range(3)]
    outlined(painter, *back)
    outlined(painter, (WOOD, (74, 71, 52, 3)))
    blocks(painter, EDGE, (78, 74, 2, 7), (119, 74, 2, 7), (78, 54, 2, 18))


def draw_swing_frame(painter):
    bar = "#c8505a"
    for foot, way in ((127, 1), (165, -1)):
        for step in range(62):
            blocks(painter, bar, (foot + way * (step // 10), GROUND - step, 2, 1))
    blocks(painter, bar, (131, 18, 33, 2))
    blocks(painter, "#8a3b44", (131, 20, 33, 1))


def draw_seat(painter, angle):
    """The ropes and the seat, this far to one side. It says where the seat is."""
    long = 48
    x = 147 + round(long * math.sin(angle))
    y = 21 + round(long * math.cos(angle))
    for side in (-9, 8):
        for step in range(long):
            at = step / long
            across = 147 + side + round((x - 147) * at)
            blocks(painter, "#e4d9c0", (across, 21 + round((y - 21) * at), 1, 1))
    blocks(painter, WOOD, (x - 9, y, 18, 2))
    return x, y


def draw_gym(painter):
    """Bars to climb on. The monkey thinks that it's a house."""
    for x, colour in ((168, "#4fa3ae"), (179, "#f6c844"), (190, "#4fa3ae")):
        blocks(painter, colour, (x, 48, 2, GROUND - 48))
    blocks(painter, "#4fa3ae", (200, 48, 2, GROUND - 48))
    for y, colour in ((48, "#c8505a"), (72, "#c8505a")):
        blocks(painter, colour, (168, y, 34, 2))
    blocks(painter, "#c8505a", (173, 38, 24, 2))
    for step in range(10):
        blocks(painter, "#f6c844", (172 - step // 2, 39 + step, 2, 1))
        blocks(painter, "#f6c844", (196 + step // 2, 39 + step, 2, 1))


def draw_slide(painter):
    blocks(painter, "#8d93ad", (251, 34, 2, GROUND - 34), (241, 34, 2, GROUND - 34))
    for y in range(42, GROUND, 6):
        blocks(painter, "#c4c8d7", (243, y, 8, 2))
    blocks(painter, "#f6c844", (238, 36, 15, 3))
    for step in range(37):  # down it goes
        y = 37 + round(step * 1.08)
        blocks(painter, "#e8a93a", (238 - step, y, 2, 5))
        blocks(painter, "#f6c844", (238 - step, y, 2, 3))
    blocks(painter, "#f6c844", (199, 76, 5, 3))


def draw_gate(painter):
    """The way in, with a sign that nobody reads."""
    stone, light = "#8d93ad", "#a9aec4"
    for x in (256, 272):
        blocks(painter, stone, (x, 40, 5, GROUND - 40))
        blocks(painter, light, (x, 40, 2, GROUND - 40), (x - 1, 37, 7, 3))
    blocks(painter, EDGE, (257, 30, 19, 9))
    blocks(painter, "#5f9e6e", (258, 31, 18, 7))
    for letter in range(4):
        blocks(painter, "#fdf8ec", (260 + letter * 4, 33, 2, 3))


def draw_bicycle(painter, x, y, mirrored, turn):
    """Two wheels, one bell. He's bigger than it is, and it copes."""
    painter.save()
    if mirrored:
        painter.translate(2 * x + 33, 0)
        painter.scale(-1, 1)
    ring = [(3, 0, 5, 1), (3, 10, 5, 1), (0, 3, 1, 5), (10, 3, 1, 5)]
    ring += [(1, 1, 2, 2), (8, 1, 2, 2), (1, 8, 2, 2), (8, 8, 2, 2)]
    for wheel in (0, 21):
        tyre = [(x + wheel + a, y + 5 + b, c, d) for a, b, c, d in ring]
        blocks(painter, "#262432", *tyre)
        across = (x + wheel + 1, y + 10, 9, 1)
        blocks(painter, "#c4c8d7", (x + wheel + 5, y + 6, 1, 9) if turn % 2 else across)
    red = "#c8505a"
    blocks(painter, red, (x + 8, y + 3, 15, 2), (x + 15, y + 5, 2, 6))
    blocks(painter, red, (x + 6, y + 9, 10, 2))
    blocks(painter, red, (x + 23, y, 2, 7), (x + 25, y + 7, 2, 4), (x + 8, y + 5, 2, 4))
    blocks(painter, "#3e3c4e", (x + 5, y + 1, 7, 2), (x + 22, y - 1, 6, 2))
    blocks(painter, "#f6c844", (x + 27, y - 3, 2, 2))
    painter.restore()
