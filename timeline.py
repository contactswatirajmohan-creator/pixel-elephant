"""Notes the time that you did things, so that a day can be told in order.

It only knows what you tell him: a tick, or a "Sit with me". It never looks at
what else is on your screen. If this file got lost, your ticks would still be safe.
"""

import diary
import safe_file

FILE = diary.FOLDER / "timeline.json"


def read():
    """Every day, and what happened on it. Notes that make no sense are left out."""
    book = safe_file.read(FILE)
    return {
        day: [note for note in notes if is_note(note)]
        for day, notes in book.items()
        if isinstance(notes, list)
    }


def is_note(note):
    if not isinstance(note, dict):
        return False
    return all(isinstance(note.get(part), str) for part in ("what", "tag", "at"))


def on(day):
    return read().get(day, [])


def add(day, what, tag, **more):
    """Such as add("2026-12-23", "habit", "Read a page"). The time is now."""
    book = read()
    note = {"what": what, "tag": tag, "at": diary.now().strftime("%H:%M"), **more}
    book.setdefault(day, []).append(note)
    safe_file.write(FILE, book)


def take_out(what, tag, day=None):
    """You unticked it, so it didn't happen. With no day, look through all of them."""
    book = read()
    for when in [day] if day else list(book):
        notes = book.get(when, [])
        book[when] = [n for n in notes if (n["what"], n["tag"]) != (what, tag)]
    safe_file.write(FILE, {when: notes for when, notes in book.items() if notes})


def rename_habit(old, new):
    """The times go along with the new words."""
    book = read()
    for notes in book.values():
        for note in notes:
            if (note["what"], note["tag"]) == ("habit", old):
                note["tag"] = new
    safe_file.write(FILE, book)


def times(day):
    """When each thing was done, by what it was and its name tag."""
    return {(note["what"], note["tag"]): note["at"] for note in on(day)}


def sittings(day):
    """Each "Sit with me" of this day: when it ended, how long it was, and for what."""
    return [
        (note["at"], note["minutes"], note["tag"])
        for note in on(day)
        if note["what"] == "sat" and type(note.get("minutes")) is int
    ]
