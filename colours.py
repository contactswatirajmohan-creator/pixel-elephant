"""The colour of the paper. Add your own to the list, and it joins the round."""

from PySide6.QtGui import QColor

import diary
import safe_file
from pixels import HOVER, LINK, PAPER

FILE = diary.FOLDER / "colour.json"

# For each one: the paper, a slightly darker shade, and the colour of small words
PAPERS = {
    "Cream": ("#fdf8ec", "#f6ecd0", "#a06a00"),
    "Lilac fog": ("#e4dcef", "#d4c9e4", "#6f4a00"),
    "Mint milk": ("#dcecdd", "#c9dfcc", "#6f4a00"),
    "Peach tea": ("#fbe0cd", "#f3cdb3", "#6f4a00"),
    "Duck egg blue": ("#d5e6e9", "#bfd7dc", "#6f4a00"),
}
FIRST = "Cream"


def chosen():
    name = safe_file.read(FILE).get("paper")
    return name if name in PAPERS else FIRST


def wear():
    """Paint the shared colours. Everything that uses them changes with them."""
    for colour, code in zip((PAPER, HOVER, LINK), PAPERS[chosen()]):
        colour.setRgb(QColor(code).rgb())


def next_one():
    names = list(PAPERS)
    name = names[(names.index(chosen()) + 1) % len(names)]
    safe_file.write(FILE, {"paper": name})
    wear()
    return name


def dress(style):
    """The same style sheet, in the colours you chose."""
    for old, new in zip(PAPERS[FIRST], PAPERS[chosen()]):
        style = style.replace(old, new)
    return style
