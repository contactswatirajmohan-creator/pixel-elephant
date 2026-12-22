import json
import os
from datetime import datetime
from pathlib import Path

# One readable file, next to the code. It never goes to GitHub.
FOLDER = Path(__file__).parent / "data"
FILE = FOLDER / "diary.json"


def read():
    """Return what the elephant remembers, or an empty diary."""
    try:
        notes = json.loads(FILE.read_text(encoding="utf-8"))
        if isinstance(notes, dict):
            return notes
    except FileNotFoundError:
        return {}  # we have never met
    except (OSError, ValueError):
        pass

    # The file is damaged. Keep it for a look later, and start a fresh one.
    try:
        FILE.replace(FOLDER / "diary-damaged.json")
    except OSError:
        pass
    return {}


def write(notes):
    """Save the whole diary, or leave the old one untouched if that fails."""
    draft = FOLDER / "diary-draft.json"
    try:
        FOLDER.mkdir(exist_ok=True)
        draft.write_text(json.dumps(notes, indent=2), encoding="utf-8")
        os.replace(draft, FILE)  # swap the finished page in, all at once
    except OSError as problem:
        print("Couldn't write the diary:", problem)


def list_in(notes, name):
    """Fetch a list from the diary, or an empty one if it isn't there."""
    found = notes.get(name)
    return found if isinstance(found, list) else []


def now():
    return datetime.now().astimezone().replace(microsecond=0)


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
