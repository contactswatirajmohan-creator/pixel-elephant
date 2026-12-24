"""What you told the elephant about yourself. It stays on your Mac."""

import diary
import safe_file

FILE = diary.FOLDER / "about-you.json"

WORDS = ("your name", "my name")
LISTS = ("goals", "habits", "less of")

# Suggestions for the first meeting. All of them can be changed or removed.
SUGGESTED_HABITS = [
    "Drink enough water",
    "Get some exercise",
    "Eat healthy meals",
    "Be kind to at least one person",
]


def read():
    """Return your answers, leaving out anything that makes no sense."""
    notes = safe_file.read(FILE)
    answers = {}
    for name in WORDS:
        if isinstance(notes.get(name), str):
            answers[name] = notes[name]
    for name in LISTS:
        if name in notes:
            found = safe_file.list_in(notes, name)
            answers[name] = [item for item in found if isinstance(item, str)]
    return answers


def write(answers):
    safe_file.write(FILE, answers)


def have_met():
    return FILE.exists()


def pet_name(otherwise="Elephant"):
    """The name you gave him, or these words if he doesn't have one yet."""
    return (read().get("my name") or "").strip() or otherwise
