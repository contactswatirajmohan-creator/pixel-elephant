"""Draws his friends, what they know about, and the things to play on.

Both views of the park use these. Everything stands on the ground at y = 80, wherever it
is. "place" then moves it to the right spot, and can make it smaller.
"""

import math
from contextlib import contextmanager

from PySide6.QtGui import QColor

import park_art
from land import GROUND, HERO, WALK, blocks
from pixels import draw_elephant, draw_rows

EDGE = "#3e3c4e"
WOOD = "#c99b6b"
ROUND_TRIP = 30  # how many pictures it takes to go up the ladder and down the slide

# The middle of each thing, and how wide and how tall it is
SIZES = {
    "duck": (0, 26, 22),
    "giraffe": (50, 40, 60),
    "cheetah": (111, 24, 34),
    "tortoise": (137, 26, 20),
    "monkey": (184, 22, 32),
    "owl": (0, 18, 26),
    "frog": (0, 22, 22),
    "bench": (100, 54, 28),
    "swing": (147, 42, 64),
    "slide": (226, 56, 52),
    "gym": (185, 37, 44),
    "bicycle": (228, 36, 20),
    "chest": (0, 24, 18),
}


@contextmanager
def place(painter, name, x, y, size=1):
    """Whatever is drawn inside this ends up with its feet at x, y."""
    painter.save()
    painter.translate(x, y)
    painter.scale(size, size)
    painter.translate(-SIZES[name][0], -GROUND)
    yield
    painter.restore()


def draw_thing_in_park(painter, name, beat, is_on_it=False):
    """A friend, or something to play on. It doesn't matter where it is."""
    draw = DRAWINGS[name]
    if name == "swing":
        draw_swing_frame(painter)
        if not is_on_it:
            draw_seat(painter, 0)
    elif name in ("bench", "slide", "gym"):
        draw(painter)
    elif name == "bicycle":
        if not is_on_it:
            draw_bicycle(painter, 212, 64)
    else:
        draw(painter, beat)


# --- His friends, and what each of them has with them ---


def draw_duck(painter, beat):
    """A top hat, and its savings."""
    put(painter, park_art.COINS, 10, GROUND - 7)
    y = GROUND - 11 + beat % 2
    put(painter, park_art.DUCK, -7, y)
    put(painter, park_art.TOP_HAT, -3, y - 3)


def draw_telescope(painter):
    """It has to be a very tall telescope."""
    for step in range(46):  # three legs
        for lean in (-1, 0, 1):
            x = 26 + round(lean * step / 7)
            blocks(painter, WOOD, (x, 34 + step, 1, 1))
    for step in range(15):
        thick = 5 if step > 9 else 4
        blocks(painter, EDGE, (34 - step, 34 - step // 2, 2, thick + 2))
        blocks(painter, "#5a78b0", (34 - step, 35 - step // 2, 2, thick))
    blocks(painter, "#f6c844", (24, 30, 2, 6), (31, 34, 1, 5))
    blocks(painter, "#a9e0e0", (19, 27, 1, 6))


def draw_giraffe_there(painter, beat):
    draw_telescope(painter)
    draw_giraffe(painter)
    blink = beat % 13 == 0
    blocks(painter, "#d9a35c" if blink else "#262432", (42, 30, 1, 2))


def draw_cheetah(painter, beat):
    """A monocle, for looking into minds."""
    cheetah = park_art.CHEETAH_BLINKS if beat % 9 == 0 else park_art.CHEETAH
    put(painter, park_art.TAILS[beat // 3 % 2], 119, 72)
    put(painter, cheetah, 101, 58)
    put(painter, park_art.MONOCLE, 112, 62)


def draw_tortoise(painter, beat):
    """There's a garden on its back. It didn't notice it growing."""
    slow = beat // 40 % 3  # it does move
    put(painter, park_art.GARDEN, 128 + slow, 62)
    put(painter, park_art.TORTOISE, 126 + slow, 68)


def draw_monkey(painter, beat):
    """A hard hat and a spanner. Nobody asked for either."""
    sway = round(1.5 * math.sin(beat / 2))
    for arm, bar in ((175, 178), (191, 188)):  # it's holding on to the bars
        for up in range(9):
            x = arm + sway + round((bar - arm - sway) * up / 8)
            blocks(painter, EDGE, (x - 1, 69 - up, 4, 1))
            blocks(painter, "#8a5c44", (x, 69 - up, 2, 1))
    put(painter, park_art.MONKEY, 175 + sway, 60)
    put(painter, park_art.HARD_HAT, 177 + sway, 56)
    put(painter, park_art.SPANNER, 194 + sway, 71)


def draw_owl(painter, beat):
    """An old hat, with a feather. It says that it isn't one of its own."""
    bob = beat // 6 % 2
    owl = park_art.OWL
    if beat % 10 == 0:  # it blinks
        owl = [row.replace("w", "n") if 2 < y < 7 else row for y, row in enumerate(owl)]
    put(painter, owl, -7, GROUND - 15)
    put(painter, park_art.OLD_HAT, -6, GROUND - 19 + bob)


def draw_chest(painter, beat):
    """The treasure is what you know. It glints now and then."""
    y = GROUND - 16
    blocks(painter, EDGE, (-11, y + 1, 22, 16), (-10, y, 20, 1))
    blocks(painter, "#8a6444", (-10, y + 1, 20, 6), (-10, y + 9, 20, 7))
    blocks(painter, WOOD, (-9, y + 1, 18, 2), (-9, y + 10, 18, 2))
    blocks(painter, "#f6c844", (-7, y + 1, 2, 15), (5, y + 1, 2, 15))
    blocks(painter, "#f6c844", (-3, y + 6, 6, 5), (-10, y + 7, 20, 1))
    blocks(painter, EDGE, (-1, y + 8, 2, 2))
    if beat % 14 < 2:
        blocks(painter, "#fdf8ec", (8, y - 3, 1, 5), (6, y - 1, 5, 1))


def draw_frog(painter, beat):
    """A beret and a book, on a lily pad."""
    blocks(painter, "#4f8a56", (-11, GROUND - 2, 22, 3), (-8, GROUND - 3, 16, 5))
    breath = beat // 3 % 2
    put(painter, park_art.FROG, -8, GROUND - 13)
    put(painter, park_art.BERET, -4, GROUND - 15 - breath)
    put(painter, park_art.BOOK, -5, GROUND - 5)


# --- Him, playing ---


def draw_swinging(painter, beat):
    x, y = draw_seat(painter, 0.62 * math.sin(beat * 0.55))
    put_him(painter, "sit", x - HERO // 2, y - 29)
    blocks(painter, WOOD, (x - 9, y, 18, 2))


def draw_sliding(painter, beat):
    now = beat % ROUND_TRIP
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


def draw_on_bench(painter, beat):
    put_him(painter, "sit blink" if beat % 11 == 0 else "sit", 72, 44)


def draw_on_gym(painter, beat):
    """Sitting on the very top."""
    put_him(painter, "sit", 169 + round(math.sin(beat)), 9)


PLAYING = {
    "swing": draw_swinging,
    "slide": draw_sliding,
    "bench": draw_on_bench,
    "gym": draw_on_gym,
}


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


def draw_bicycle(painter, x, y, mirrored=False, turn=0):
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


DRAWINGS = {
    "duck": draw_duck,
    "giraffe": draw_giraffe_there,
    "cheetah": draw_cheetah,
    "tortoise": draw_tortoise,
    "monkey": draw_monkey,
    "owl": draw_owl,
    "frog": draw_frog,
    "bench": draw_bench,
    "swing": draw_swing_frame,
    "slide": draw_slide,
    "gym": draw_gym,
    "bicycle": draw_bicycle,
    "chest": draw_chest,
}
