"""Every month shows how something grew, in five pictures. This picks the right ones.

A day always keeps the pictures of its own month. To change one, open its set_ file.
Each has ABOUT, PICTURES, HONEST and KINDS. A kind is one picture, with its real name
and true facts, and each one is for another 20% of the day. Add your own facts, but
check them first.
"""

from datetime import date

import months
import set_birds
import set_clocks
import set_computers
import set_elephants
import set_flight
import set_light
import set_messages
import set_music
import set_star_life
import set_telescopes
import set_thinking_machines
import set_writing
from month_art import COLOURS
from pixels import draw_rows

SETS = [
    set_computers,  # January
    set_elephants,
    set_flight,
    set_thinking_machines,
    set_writing,
    set_light,
    set_messages,
    set_music,
    set_telescopes,
    set_birds,
    set_clocks,
    set_star_life,  # December
]
STEPS = ["0 to 19%", "20 to 39%", "40 to 59%", "60 to 79%", "80 to 100%"]
NO_DAY = ("Only a dot", "Not a day with me yet")


def set_for(day):
    """The pictures for a day, or for a whole month."""
    return SETS[int(day[5:7]) - 1]


def kind_of(part, day):
    """Which picture a day has: a new one every 20%. Part goes from 0 to 1."""
    return set_for(day).KINDS[min(int(part * len(STEPS)), len(STEPS) - 1)]


def draw_picture(painter, x, y, part, day, scale):
    painter.save()
    painter.translate(x, y)
    picture = kind_of(part, day)["picture"]
    draw_rows(painter, picture, COLOURS, scale, mirrored=False)
    painter.restore()


def in_words(part, day):
    """Such as "RED SUPERGIANT, like Betelgeuse. It's enormous."."""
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
    title = this_set.ABOUT.split(",")[0]  # such as "the evolution of computers"
    pages = [{"title": title.capitalize(), "text": "", "legend": day}]
    for number, kind in enumerate(this_set.KINDS):
        facts = "\n\n".join(kind["facts"])
        text = f"{STEPS[number]} of your habits.\n\n{kind['is']}\n\n{facts}"
        sky = (number / len(STEPS), day)
        pages.append({"title": kind["name"], "text": text, "sky": sky})
    pages.append({"title": "The honest bit", "text": this_set.HONEST})
    if day[:7] == months.this_month():
        pages.append(what_is_next())
    return [{"kind": "for real", **page} for page in pages]


def what_is_next():
    """A look at next month's pictures."""
    month = months.after(months.this_month())
    name = months.name(month)
    text = (
        f"In {name} your days show {set_for(month).ABOUT}.\n\nThe days you have now "
        "keep their own pictures. I'm not a monster."
    )
    return {"title": f"Coming in {name}", "text": text, "sky": (1, month)}
