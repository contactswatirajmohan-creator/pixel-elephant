"""What all the monthly pictures share: their colours, and how to cut them out."""

WIDE = 14  # chunky pixels across
TALL = 16  # and down

COLOURS = {
    "k": "#2b2640",  # the outline
    "w": "#fdf8ec",  # cream
    "y": "#f6c844",  # yellow, orange, red and dark red
    "o": "#ee8a3c",
    "r": "#d9553f",
    "e": "#9c3b3b",
    "p": "#e8a6b4",  # pink
    "v": "#a77fd0",  # violet, and darker
    "V": "#6b4a9c",
    "l": "#c6e4f7",  # pale blue, blue and dark blue
    "b": "#5b9fd6",
    "d": "#3f74ad",
    "g": "#7dbb6a",  # green, and darker
    "G": "#4a8a55",
    "s": "#ead08f",  # sand, light wood and dark wood
    "t": "#c99b6b",
    "n": "#8a5f3f",
    "a": "#b9bccb",  # grey, and darker
    "A": "#80849a",
}


def cut_out(text):
    """Turn a page of letters into pictures. There's an empty line between them.

    One letter is one pixel, and a dot is nothing at all. A short picture is moved
    down a little, so that it ends up in the middle.
    """
    pictures = []
    for block in text.strip().split("\n\n"):
        rows = block.split("\n")
        above = (TALL - len(rows)) // 2
        pictures.append([""] * above + rows)
    return pictures
