"""What his friends in the park look like, one letter for each pixel."""

COLOURS = {
    "k": "#3e3c4e",  # outline
    "e": "#262432",  # eyes
    "w": "#ffffff",
    "c": "#fdf3dc",  # cream
    "y": "#eebb58",  # cheetah
    "s": "#8a5a34",  # spots
    "p": "#e8a0a8",  # pink
    "b": "#8a5c44",  # monkey
    "t": "#e6bd94",  # its face
    "g": "#7fae6b",  # tortoise
    "d": "#5f7f4a",  # its shell
    "m": "#8aa45c",
    "h": "#a9cf8e",
    "o": "#ee9a3a",  # beak
    "r": "#c8505a",  # tie
    "x": "#d3dae6",  # a shadow on white
    "n": "#9a6b45",  # owl
    "u": "#6f4a30",  # its wings
    "f": "#9bd05f",  # frog
    "v": "#6fa83e",
    "Y": "#f6c844",  # a hard hat
    "G": "#c79a2e",
    "P": "#6a4a8a",  # an old velvet hat
    "R": "#c8505a",  # a beret
}


def both_sides(half):
    """Draw the left side, and get the right side for free."""
    return [row + row[::-1] for row in half]


# Only the left half: a cheetah is the same on both sides, more or less
CHEETAH = both_sides(
    [
        "..kkk.....",
        ".kyyyk....",
        ".kypyykkkk",
        ".kyyyyyyys",
        "..kysyysyy",
        ".kyyyyyyyy",
        ".kyycceyyy",
        ".kyyceeyyy",
        ".kyyceesyc",
        ".kppyyyscc",
        "..kpyyyscp",
        "...kyyysce",
        "....kkkccc",
        "...kyykkkk",
        "..kyysyycc",
        "..kyyyyycc",
        ".kysyyyycc",
        ".kyyyysycc",
        ".kyysyyycc",
        ".kyyyyykyc",
        ".kccyycyyk",
        "..kkkkkkkk",
    ]
)
SHUT = str.maketrans("ce", "yy")
CHEETAH_BLINKS = [
    row.translate(SHUT) if place in (6, 7) else row for place, row in enumerate(CHEETAH)
]
TAILS = [  # two ways to hold a tail
    ["..kkk", ".kyyk", ".kskk", ".kyk.", "kyyk.", "ksk..", "kk..."],
    [".....", "..kkk", ".ksyk", "kyykk", "kyk..", "ksk..", "kk..."],
]

MONKEY = both_sides(
    [
        ".....kkkk",
        "...kkbbbb",
        "..kbbbbbb",
        "kkkbttttb",
        "kttbttttt",
        "kttbteett",
        ".kkbteett",
        "...kttttt",
        "...kttttk",
        "....kkttt",
        "....kkkkk",
        "...kbbbbb",
        "...kbbttt",
        "...kbbttt",
        "...kbbbtt",
        "....kbbbb",
        "....kbbkk",
        "....kttk.",
        "....kkkk.",
    ]
)

TORTOISE = [
    ".......kkkkkk.........",
    ".....kkddmmddkk.......",
    "....kddmmddmmddk......",
    "...kdmmddmmddmmdk.....",
    "...kddddddddddddk.kkk.",
    "..kdmmmdmmmmdmmmdkhhhk",
    "..kdmmmdmmmmdmmmdkheHk",
    "..kkkkkkkkkkkkkkkkhhhk",
    ".kggkhhhhhhhhhhhhhhgk.",
    "..kkhhhkkkkkkkhhhkkk..",
    "...kgggk.....kgggk....",
    "...kkkkk.....kkkkk....",
]
TORTOISE = [row.replace("H", "h") for row in TORTOISE]

OWL = both_sides(
    [
        "..k....",
        "..kkkkk",
        ".knnnnn",
        ".knwwwn",
        ".kwwkkw",
        ".kwwkkw",
        ".knwwwo",
        ".kunnno",
        "kuunccc",
        "kuuccnc",
        "kuunccc",
        "kuuccnc",
        ".kunccc",
        "..kkkkk",
        "...oo.o",
    ]
)

FROG = both_sides(
    [
        "..kkk...",
        ".kwwwk..",
        ".kwkwkkk",
        ".kffffff",
        "kfffffff",
        "kffkffff",
        ".kffkkkk",
        "..kvfccc",
        ".kvfkccc",
        "kvfffkcc",
        "kvvffkcc",
        ".kkkkkkk",
    ]
)

# What they wear, so that you can see what they know about
TOP_HAT = [".kkkkk.", ".kkkkk.", ".krrrk.", "kkkkkkk"]
MONOCLE = [
    ".kkkk..",
    "k....k.",
    "k....k.",
    "k....k.",
    "k....k.",
    ".kkkk..",
    ".....w.",
    "......w",
    "......w",
    ".....w.",
    ".....w.",
]
GARDEN = [
    "....h........",
    "...hgh....p..",
    "..hgggh..pYp.",
    "...hgh.p..p..",
    "....s.pYp.g..",
    "....s..p..g..",
    "....s..g..g..",
]
HARD_HAT = [
    "....kkkkkk....",
    "..kkYYYYYYkk..",
    ".kYYYYGGYYYYk.",
    ".kYYYYGGYYYYk.",
    "kGGGGGGGGGGGGk",
    "kkkkkkkkkkkkkk",
]
SPANNER = ["x.x", "xxx", ".x.", ".x.", ".x.", "xxx", "x.x"]
OLD_HAT = [
    "............ww",
    "..........www.",
    "....kkkkkwww..",
    "...kPPPPPkw...",
    "..kPPPPPPPk...",
    "kkkYYYYYYYkkk.",
    ".kkkkkkkkkkk..",
]
BERET = ["....k...", "..RRRRR.", ".RRRRRRR", ".RRRRRR."]
BOOK = ["rrrrrrrrrrr", "rwwwwrwwwwr", "rwkkwrwkkwr", "rwwwwrwwwwr", "rrrrrrrrrrr"]
COINS = ["..YYY..", "..GGG..", ".YYYYY.", ".GGGGG.", "YYYYYYY", "GGGGGGG"]

DUCK = [
    ".....kkkk....",
    "....kwwwwk...",
    "....kwwewkk..",
    "....kwwwwooo.",
    "....kwwwwkk..",
    "k...kkwwrk...",
    "kkkkwwwrrwk..",
    "kwwwxxwwrwwk.",
    "kwwxxxxwwwwk.",
    ".kwwwwwwwwk..",
    "..kkkkkkkk...",
]

HEART = [".p.p.", "ppppp", "ppppp", ".ppp.", "..p.."]
DOTS = ["kkkkkkkkk", "kccccccck", "kcecececk", "kccccccck", "kkkkkkkkk", "...kk...."]
