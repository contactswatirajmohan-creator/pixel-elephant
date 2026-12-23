"""Every month has its own set of pictures, and this picks the right one.

A day always keeps the pictures of its own month, so old months never change. To add
a set, copy the shape of set_planets.py, and give it a month in SETS.
"""

from datetime import date

import months
import set_planets
import set_stars
from pixels import draw_rows

WIDE = 14  # chunky pixels across
TALL = 16  # and down

SETS = {1: set_planets, 12: set_stars}  # January is 1, and December is 12
NO_DAY = ("Only a dot", "Not a day with me yet")


def set_for(day):
    """A day, or a whole month. A month with no set of its own gets the stars."""
    return SETS.get(int(day[5:7]), set_stars)


def kind_of(part, day):
    """Which picture a day has. Part is how much of it is done, from 0 to 1."""
    return [kind for kind in set_for(day).KINDS if part >= kind["least"]][-1]


def draw_picture(painter, x, y, part, day, scale):
    painter.save()
    painter.translate(x, y)
    picture = kind_of(part, day)["picture"]
    draw_rows(painter, picture, set_for(day).COLOURS, scale, mirrored=False)
    painter.restore()


def in_words(part, day):
    """Such as "GAS GIANT, like Saturn. It's got rings."."""
    kind = kind_of(part, day)
    like = f", {kind['like']}" if kind["like"] else ""
    return f"{kind['name'].upper()}{like}. {kind['says']}"


def fact_for(part, day):
    """One true thing about it. Each day has its own, and it stays the same."""
    facts = kind_of(part, day)["facts"]
    return "For real: " + facts[date.fromisoformat(day).toordinal() % len(facts)]


def legend_pages(day):
    """The key comes first, then a page for each picture, and what's coming next."""
    this_set = set_for(day)
    pages = [{"title": "What the pictures mean", "text": "", "legend": day}]
    for kind in this_set.KINDS:
        facts = "\n\n".join(kind["facts"][:3])
        text = f"{kind['is']}\n\n{facts}"
        pages.append({"title": kind["name"], "text": text, "sky": (kind["least"], day)})
    pages.append({"title": "The honest bit", "text": this_set.HONEST})
    if day[:7] == months.this_month():
        pages += what_is_next()
    return [{"kind": "for real", **page} for page in pages]


def what_is_next():
    """A look at next month's pictures, if they're different ones."""
    month = months.after(months.this_month())
    next_set = set_for(month)
    if next_set is set_for(months.this_month()):
        return []
    name = months.name(month)
    text = (
        f"In {name} your days grow {next_set.ABOUT}.\n\nThe days you have now keep "
        "their own pictures. I'm not a monster."
    )
    return [{"title": f"Coming in {name}", "text": text, "sky": (1, month)}]
