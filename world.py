"""The rules for his world: how you earn lanterns, and which places they open.

A lantern is never spent and never taken away. Habits are the slow way: one lantern
for a day when you did most of them. Finishing today's tasks is the fast way.
"""

import math
import random

import diary
import goals
import habits
import look_back
import safe_file
from world_places import PLACES

FILE = diary.FOLDER / "world.json"
STRONG = 0.75  # how many of the day's habits make it a strong day
FOR_HABITS = 1  # lanterns for a strong day
FOR_TASKS = 2  # and for finishing everything on today's list
MOST_NAMED = 3  # how many finished tasks to name on a postcard

# How many lanterns each place needs. The first one is open from the start.
NEEDS = [0, 7, 17, 29, 43, 57, 71, 85]


def read():
    notes = safe_file.read(FILE)
    lit = notes.get("lit")
    seen = notes.get("seen")
    return {
        "lit": {
            tag: count
            for tag, count in (lit if isinstance(lit, dict) else {}).items()
            if type(count) is int and count > 0
        },
        "cards": [c for c in safe_file.list_in(notes, "cards") if is_card(c)],
        "seen": seen if type(seen) is int else 0,  # how many places you've been shown
        "free": notes.get("free"),  # the last day you said there were no tasks
    }


def is_card(card):
    if not isinstance(card, dict) or not look_back.is_day(card.get("day")):
        return False
    place, number = card.get("place"), card.get("number")
    if type(place) is not int or not 0 <= place < len(PLACES):
        return False
    return type(number) is int and 0 <= number < len(PLACES[place]["cards"])


def write(notes):
    safe_file.write(FILE, notes)


# --- Lanterns ---


def begin():
    """The first time, light one for every strong day you've already had."""
    if safe_file.read(FILE):
        return
    notes = read()
    for day in look_back.diary_of_ticks():
        if is_strong(day):
            notes["lit"][f"habits {day}"] = FOR_HABITS
    write(notes)


def is_strong(day):
    """Did you do most of your habits on this day?"""
    part = look_back.days_between(day, day)[0]["part"]
    return part is not None and part >= STRONG


def light(tag, count):
    """Each thing you do only lights its lanterns once."""
    begin()
    notes = read()
    if tag not in notes["lit"]:
        notes["lit"][tag] = count
        write(notes)


def lanterns():
    return sum(read()["lit"].values())


def after_habit(day):
    """You ticked a habit for this day. Was that most of them?"""
    if is_strong(day):
        light(f"habits {day}", FOR_HABITS)


def after_task(tag):
    """You finished this step. Returns True if that was the last one on today's list."""
    steps = goals.for_today()
    if tag not in [step["id"] for step in steps]:
        return False  # it wasn't on the list
    if not all(step.get("done") for step in steps):
        return False
    light(f"tasks {habits.today()}", FOR_TASKS)
    send_card([step["name"] for step in steps])
    return True


def habits_needed(count):
    """How many of this many habits make it a strong day."""
    return math.ceil(count * STRONG)


def is_lit(what):
    """Have you earned today's lantern for "habits", or for "tasks"?"""
    return f"{what} {habits.today()}" in read()["lit"]


# --- A day with no tasks ---


def is_free():
    """Did you say there's nothing to do today? Adding a task undoes it."""
    return read()["free"] == habits.today() and not goals.for_today()


def tick_free():
    """No tasks today, or some after all. No lantern for it, and nothing lost."""
    begin()
    write({**read(), "free": None if is_free() else habits.today()})
    return is_free()


# --- Places ---


def how_many_open():
    have = lanterns()
    return sum(1 for need in NEEDS if need <= have)


def to_next():
    """How many lanterns you have towards the next place, and how many it needs."""
    count = how_many_open()
    if count == len(PLACES):
        return None
    return lanterns() - NEEDS[count - 1], NEEDS[count] - NEEDS[count - 1]


def has_new_place():
    return how_many_open() > read()["seen"]


def mark_places_as_seen():
    write({**read(), "seen": how_many_open()})


# --- Postcards ---


def send_card(did):
    """One for each day that you finish your tasks. It says what you finished."""
    notes = read()
    today = [card for card in notes["cards"] if card["day"] == habits.today()]
    if today:
        today[0]["did"] = did  # you added something, and you finished that as well
    else:
        place, number = pick_card(notes["cards"])
        card = {"day": habits.today(), "place": place, "number": number, "did": did}
        notes["cards"].append(card)
    write(notes)


def pick_card(sent):
    """One you haven't had, from a place that's open. If you've had them all, any."""
    had = [(card["place"], card["number"]) for card in sent]
    every = [
        (place, number)
        for place in range(how_many_open())
        for number in range(len(PLACES[place]["cards"]))
    ]
    fresh = [card for card in every if card not in had]
    return random.choice(fresh or every)


def cards():
    """Your postcards, newest first."""
    return sorted(read()["cards"], key=lambda card: card["day"], reverse=True)


def has_new_card():
    return any(not card.get("seen") for card in cards())


def mark_card_as_seen(day):
    notes = read()
    for card in notes["cards"]:
        if card["day"] == day:
            card["seen"] = True
    write(notes)


def what_you_did(card):
    names = [name for name in safe_file.list_in(card, "did") if isinstance(name, str)]
    more = len(names) - MOST_NAMED
    words = ", ".join(names[:MOST_NAMED]) + (f", and {more} more" if more > 0 else "")
    return f"You finished: {words}." if words else ""
