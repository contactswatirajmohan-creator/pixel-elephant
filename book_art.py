"""Pictures for the bookshop. Every book has the same shape, with its own colours.

One letter is one pixel, like things_art.py. A dot means "see-through".
"""

# C is the cover, S is the spine, and # is where the small picture goes
SHAPE = [
    "..ooooooooooooo.",
    ".oSCCCCCCCCCCCo.",
    ".oSCCCCCCCCCCCo.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCC########Co.",
    ".oSCCCCCCCCCCCo.",
    ".oSCCCCCCCCCCCo.",
    ".oSooooooooooooo",
    ".oowcwwcwwwcwwwo",
    "..ooooooooooooo.",
    "................",
]

# What he holds when he's reading. You see the outside of it.
OPEN = [
    ".oooooo.oooooo.",
    "owwwwwwowwwwwwo",
    "oCCCCCCSCCCCCCo",
    "oCCCCCCSCCCCCCo",
    "oCCCCCCSCCCCCCo",
    "oCCCCCCSCCCCCCo",
    "oooooooSooooooo",
]


def cover(front, spine, drawing):
    """A closed book, with a small picture on the front."""
    spots = iter("".join(drawing).replace(".", front))
    rows = [row.replace("C", front).replace("S", spine) for row in SHAPE]
    return ["".join(next(spots) if x == "#" else x for x in row) for row in rows]


def open_book(book):
    """The same book, open. It takes its colours from the closed one."""
    front, spine = book[1][3], book[1][2]
    return [row.replace("C", front).replace("S", spine) for row in OPEN]


NIGHT = cover(
    "d",
    "b",
    [
        "...yy..w",
        "..yy....",
        "..yy..w.",
        "..yyy...",
        "w..yyyy.",
        "......w.",
        ".w......",
    ],
)
CELLAR = cover(
    "o",
    "b",
    [
        "yyyyyyyy",
        "g.......",
        "gggg....",
        "...g....",
        "...gggg.",
        "......g.",
        "......gg",
    ],
)
BROTHERS = cover(
    "r",
    "b",
    [
        "...y....",
        "..yyy...",
        "..yyy...",
        ".yynyy..",
        ".ynynyy.",
        ".yynyyy.",
        "..yyyy..",
    ],
)
CLOCK = cover(
    "n",
    "b",
    [
        "..cccc..",
        ".cccocc.",
        "ccccoccc",
        "ccccoccc",
        "cccooocc",
        ".cccccc.",
        "..cccc..",
    ],
)
DIAMOND = cover(
    "e",
    "o",
    [
        "........",
        ".aawwaa.",
        "aawwaaaa",
        ".aaaass.",
        "..aass..",
        "...as...",
        "........",
    ],
)
BOAT = cover(
    "a",
    "s",
    [
        "...o....",
        "...ow...",
        "...oww..",
        "...owww.",
        "nnnonnnn",
        ".nnnnnn.",
        "ssssssss",
    ],
)
BEETLE = cover(
    "t",
    "n",
    [
        "o......o",
        ".o.oo.o.",
        "..oooo..",
        "oonoonoo",
        "..onno..",
        "oonoonoo",
        "...oo...",
    ],
)
COLUMN = cover(
    "c",
    "g",
    [
        ".gggggg.",
        "..g..g..",
        "..g.gg..",
        "..g..g..",
        "..gg.g..",
        "..g..g..",
        ".gggggg.",
    ],
)
LETTER = cover(
    "p",
    "r",
    [
        "........",
        "wwwwwwww",
        "wgwwwwgw",
        "wwgwwgww",
        "wwwrrwww",
        "wwwrrwww",
        "wwwwwwww",
    ],
)
GLASS = cover(
    "y",
    "n",
    [
        ".oooo...",
        "oaaaao..",
        "oawaao..",
        "oaaaao..",
        ".oooo...",
        "....oo..",
        ".....oo.",
    ],
)
STORM = cover(
    "v",
    "b",
    [
        ".gggggg.",
        "gggggggg",
        "...yy...",
        "..yy....",
        ".yyyy...",
        "...y....",
        "..y.....",
    ],
)
SHAPES = cover(
    "s",
    "d",
    [
        "........",
        ".cccc..y",
        ".c..c.yy",
        ".c..cyyy",
        ".cccc...",
        "........",
        "rrrrrrrr",
    ],
)
FLOWERS = cover(
    "l",
    "v",
    [
        "..m..m..",
        ".vwv.vm.",
        "vvvvwvvv",
        ".vwv.vv.",
        ".vv..wv.",
        "..v..v..",
        ".....v..",
    ],
)

# --- Your own books. He doesn't know what's in them, so the covers are only pretty ---

SUN = [
    "...yy...",
    ".y....y.",
    "..yyyy..",
    "y.yyyy.y",
    "..yyyy..",
    ".y....y.",
    "...yy...",
]
LEAF = [
    "......m.",
    "...mmmmm",
    "..mmmomm",
    ".mmmomm.",
    ".mmommm.",
    ".momm...",
    "mo......",
]
SEA = [
    "......w.",
    "........",
    "..w...w.",
    ".www.www",
    "w..www..",
    "aaaaaaaa",
    "aaaaaaaa",
]
HILL = [
    "......w.",
    ".....w..",
    "...o....",
    "..ooo...",
    ".ooooo.o",
    "oooooooo",
    "oooooooo",
]
DOOR = [
    "..oooo..",
    ".oyyyyo.",
    ".oyyyyo.",
    ".oyyoyo.",
    ".oyyyyo.",
    ".oyyyyo.",
    "oooooooo",
]
STAR = [
    "...w....",
    "...w..w.",
    ".wwwww..",
    "...w....",
    "...w...w",
    ".w......",
    "......w.",
]

# The front, the spine and the small picture
YOURS = [
    cover("r", "b", SUN),
    cover("a", "n", HILL),
    cover("y", "g", LEAF),
    cover("d", "b", STAR),
    cover("e", "t", DOOR),
    cover("p", "v", LEAF),
    cover("n", "o", SEA),
    cover("c", "r", HILL),
    cover("v", "d", SUN),
    cover("t", "n", STAR),
    cover("s", "r", DOOR),
]
