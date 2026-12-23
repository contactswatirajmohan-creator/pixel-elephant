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
