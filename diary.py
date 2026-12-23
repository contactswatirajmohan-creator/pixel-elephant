from datetime import date, datetime
from pathlib import Path

import safe_file

# One readable file, next to the code. It never goes to GitHub.
FOLDER = Path(__file__).parent / "data"
FILE = FOLDER / "diary.json"


def read():
    """Return what the elephant remembers, or an empty diary."""
    return safe_file.read(FILE)


def write(notes):
    safe_file.write(FILE, notes)


def now():
    return datetime.now().astimezone().replace(microsecond=0)


def exact_now():
    return datetime.now().astimezone()


def minutes_since(written):
    """How many minutes ago was this? None if we can't tell."""
    try:
        then = datetime.fromisoformat(written)
        return max(0, (now() - then).total_seconds() / 60)
    except (TypeError, ValueError):
        return None


def minutes_until(written):
    """How many minutes from now is this? 0 if it has passed or makes no sense."""
    try:
        then = datetime.fromisoformat(written)
        return max(0, (then - now()).total_seconds() / 60)
    except (TypeError, ValueError):
        return 0


def in_short(day):
    """Such as "21 Dec"."""
    day = date.fromisoformat(day)
    return f"{day.day} {day.strftime('%b')}"


def in_full(day):
    """Such as "21 December"."""
    day = date.fromisoformat(day)
    return f"{day.day} {day.strftime('%B')}"


NUMBERS = "two three four five six seven eight nine ten eleven twelve".split()


def in_words(minutes):
    """Turn a number of minutes into words: 540 becomes 'nine hours'."""
    for size, one, many in (
        (7 * 24 * 60, "a week", "weeks"),
        (24 * 60, "a day", "days"),
        (60, "an hour", "hours"),
        (1, "a minute", "minutes"),
    ):
        count = int(minutes // size)
        if count == 1:
            return one
        if count > 1:
            number = NUMBERS[count - 2] if count <= 12 else count
            return f"{number} {many}"
    return "a moment"
