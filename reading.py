"""He reads the books you give him, a bit at a time. And you can read them too.

A book is one of the things in coins.json. These are the extra notes on it:
"told": how many of his thoughts he has already told you about,
"you read it": the day you finished it, and "you said": what you thought.
"""

from datetime import date

import coins
import habits
from book_things import BOOKS

LIBRARY = "https://www.gutenberg.org/ebooks/"
DAYS = [0, 2, 5]  # how long after you gave it to him he has something to say
FOR_READING = 10  # coins for you, because he's impressed


def books():
    """The books he has, oldest first."""
    return [thing for thing in coins.read()["things"] if thing["thing"] in BOOKS]


def find(name):
    found = [book for book in books() if book["thing"] == name]
    return found[0] if found else None


def how_far(book):
    """How many of his thoughts about it he has had: 1, 2 or 3."""
    try:
        given = date.fromisoformat(book["day"])
    except ValueError:
        return len(DAYS)  # the date is damaged, so let him have finished it
    days = (date.fromisoformat(habits.today()) - given).days
    return max(1, sum(days >= wait for wait in DAYS))


def has_finished(book):
    return how_far(book) == len(DAYS)


def you_finished(book):
    return bool(book.get("you read it"))


def thoughts(book):
    """Everything he has said about it so far. Never the ending."""
    return BOOKS[book["thing"]]["thoughts"][: how_far(book)]


def what_you_said(book):
    words = book.get("you said")
    return words if isinstance(words, str) else ""


def reading_now():
    """The book he's in the middle of, or None. The newest one, if there are more."""
    unfinished = [book["thing"] for book in books() if not has_finished(book)]
    return unfinished[-1] if unfinished else None


# --- Telling you ---


def already_told(book):
    told = book.get("told")
    return told if type(told) is int else 1  # you saw the first one in the shop


def something_to_tell():
    """A book that he has got further in since he last told you, or None."""
    for book in books():
        if how_far(book) > already_told(book):
            return book["thing"]
    return None


def mark_as_told(name):
    change(name, told=how_far(find(name)))


# --- You ---


def you_read(name):
    """You've finished it too. It pays once."""
    change(name, **{"you read it": habits.today()})
    coins.pay(f"book {name}", FOR_READING)


def not_yet(name):
    """That was a wrong click. Your words stay, in case you come back."""
    change(name, **{"you read it": None})


def say(name, words):
    change(name, **{"you said": words})


def change(name, **notes_on_it):
    notes = coins.read()
    for thing in notes["things"]:
        if thing["thing"] == name:
            thing.update(notes_on_it)
    coins.write(notes)


def link(name):
    """Where you can read it for free."""
    return f"{LIBRARY}{BOOKS[name]['number']}"
