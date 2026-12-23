"""The books that you've read, and what you thought of them. Your own shelf.

Everything is in one file. A book that you take off the shelf is only put away,
so it's still in the file, and you can put it back.
"""

import uuid
from datetime import date

import book_art
import coins
import diary
import habits
import safe_file
from tales import TALES

FILE = diary.FOLDER / "my-books.json"
FOR_READING = 10  # coins for each book that you finish
LONGEST = 80  # letters in a title, or in the name of a writer


def everything():
    """Every book you've added, oldest first, with the ones you put away."""
    found = []
    for book in safe_file.list_in(safe_file.read(FILE), "books"):
        if isinstance(book, dict) and book.get("id") and book.get("title"):
            texts = {part: str(book.get(part) or "") for part in ("author", "notes")}
            number = len(found)  # the first book, the second, and so on
            title = str(book["title"])
            day = book["day"] if is_day(book.get("day")) else ""
            more = {"title": title, "number": number, "day": day}
            found.append({**book, **texts, **more})
    return found


def is_day(text):
    try:
        return date.fromisoformat(text).isoformat() == text
    except (TypeError, ValueError):
        return False


def on_the_shelf():
    return [book for book in everything() if not book.get("away")]


def put_away_ones():
    return [book for book in everything() if book.get("away")]


def find(tag):
    return next((book for book in everything() if book["id"] == tag), None)


def finished_on(day):
    return [book for book in on_the_shelf() if book["day"] == day]


def this_year():
    """How many you've finished since the first of January."""
    year = habits.today()[:4]
    return sum(book["day"].startswith(year) for book in on_the_shelf())


def add(title):
    """You've finished a book. Returns its name tag."""
    books = everything()
    tag = uuid.uuid4().hex[:8]
    books.append({"id": tag, "title": title[:LONGEST], "day": habits.today()})
    write(books)
    coins.pay(f"my book {tag}", FOR_READING)
    return tag


def change(tag, **parts):
    """Such as change(tag, notes="I cried on the bus"). A book needs a title."""
    if "title" in parts and not parts["title"].strip():
        del parts["title"]
    books = everything()
    for book in books:
        if book["id"] == tag:
            book.update(parts)
    write(books)


def write(books):
    kept = [{k: v for k, v in book.items() if k != "number"} for book in books]
    safe_file.write(FILE, {"books": kept})


def picture_of(book):
    """Its cover. The colours take turns, so two neighbours never look the same."""
    return book_art.YOURS[book["number"] % len(book_art.YOURS)]


def tale_for(book):
    """The story he tells you in return, or None when he has run out."""
    number = book["number"]
    return TALES[number] if number < len(TALES) else None
