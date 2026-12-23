"""Draws how a day grew: a star, then a planet, and a black hole when it's all done.

The more habits you ticked, the further it gets. A week and a month use it as well.
Real space doesn't work in this order. This is his space.
"""

from pixels import draw_rows

WIDE = 14  # chunky pixels across
TALL = 16  # and down

# k is the outline, y is starlight and w is the brightest part
NOT_LIT = [
    *[""] * 6,
    "......uu......",
    ".....u..u.....",
    ".....u..u.....",
    "......uu......",
]
SMALL_STAR = [
    *[""] * 5,
    "......kk......",
    ".....kyyk.....",
    "....kywwyk....",
    "....kywwyk....",
    ".....kyyk.....",
    "......kk......",
]
BIG_STAR = [
    *[""] * 2,
    "......kk......",
    ".....kyyk.....",
    ".....kyyk.....",
    "....kyyyyk....",
    ".kkkkywwykkkk.",
    "kyyyywwwwyyyyk",
    "kyyyywwwwyyyyk",
    ".kkkkywwykkkk.",
    "....kyyyyk....",
    ".....kyyk.....",
    ".....kyyk.....",
    "......kk......",
]
# b is blue, l is light and d is dark
PLANET = [
    *[""] * 3,
    "....kkkkkk....",
    "...kbbbbbbk...",
    "..kbllbbbbbk..",
    "..kblbbbbbdk..",
    "..kbbbbbdddk..",
    "..kdddbbbbbk..",
    "..kbbbbbbddk..",
    "...kbbbdddk...",
    "....kkkkkk....",
]
# p is purple, q is darker, and r is the ring
RINGED = [
    *[""] * 2,
    "....kkkkkk....",
    "...kppppppk...",
    "..kpllppppqk..",
    "..kplppppqqkrr",
    "..kppppppqqrrr",
    "..kppppprrrrr.",
    ".rrrrrrrrrqqk.",
    "rrrrrrpppqqqk.",
    "rrkpppppqqqk..",
    "...kppqqqqk...",
    "....kkkkkk....",
]
WITH_MOONS = [
    "...........ww.",
    ".y.........ww.",
    *RINGED[2:],
    "",
    ".w..........y.",
]
# e is the edge of the glow, o is orange, and k is nothing at all
BLACK_HOLE = [
    ".....eooe.....",
    "...eoyyyyoe...",
    "..eoykkkkyoe..",
    ".eoykkkkkkyoe.",
    ".oykkkkkkkkyo.",
    "eoykkkkkkkkyoe",
    "oykkkkkkkkkkyo",
    "oykkkkkkkkkkyo",
    "yyyyyyyyyyyyyy",
    "wwwwwwwwwwwwww",
    "yyyyyyyyyyyyyy",
    "eoykkkkkkkkyoe",
    ".eoykkkkkkyoe.",
    "..eoykkkkyoe..",
    "...eoyyyyoe...",
    ".....eooe.....",
]
# Each picture, and how much of the day has to be done before you see it
STAGES = [
    (1, BLACK_HOLE),
    (0.8, WITH_MOONS),
    (0.6, RINGED),
    (0.45, PLANET),
    (0.25, BIG_STAR),
]
# What each picture means, for the legend. None is a day that doesn't count.
LEGEND = [
    (None, "Not here yet, or before we met"),
    (0, "No ticks. It can wait."),
    (0.1, "Under a quarter of your habits"),
    (0.25, "A quarter or more"),
    (0.45, "About half"),
    (0.6, "Most of them"),
    (0.8, "Nearly all"),
    (1, "Every single one"),
]
COLOURS = {
    "k": "#2b2640",
    "u": "#b9add2",
    "y": "#f6c844",
    "w": "#fff3b8",
    "b": "#5b9fd6",
    "l": "#c6e4f7",
    "d": "#3f74ad",
    "p": "#a77fd0",
    "q": "#7a56a8",
    "r": "#f0a24a",
    "e": "#d9553f",
    "o": "#f28a3c",
}
# On cream paper, pale moons need to be a bit darker than starlight
MOON_COLOURS = {**COLOURS, "w": "#9a94ad"}


def picture_of(part):
    """Part is how much of the day is done, from 0 to 1. Only 1 is a black hole."""
    if part <= 0:
        return NOT_LIT
    return next((picture for least, picture in STAGES if part >= least), SMALL_STAR)


def draw_sky(painter, x, y, part, scale):
    painter.save()
    painter.translate(x, y)
    picture = picture_of(part)
    colours = MOON_COLOURS if picture is WITH_MOONS else COLOURS
    draw_rows(painter, picture, colours, scale, mirrored=False)
    painter.restore()
