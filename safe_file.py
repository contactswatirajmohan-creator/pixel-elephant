"""Reads and writes small files, carefully."""

import json
import os


def read(file):
    """Return the notes in this file, or empty notes if there are none."""
    try:
        notes = json.loads(file.read_text(encoding="utf-8"))
        if isinstance(notes, dict):
            return notes
    except FileNotFoundError:
        return {}
    except (OSError, ValueError):
        pass

    # The file is damaged. Keep it for a look later, and start a fresh one.
    try:
        file.replace(file.with_name(f"{file.stem}-damaged.json"))
    except OSError:
        pass
    return {}


def write(file, notes):
    """Save all the notes, or leave the old file untouched if that fails."""
    draft = file.with_name(f"{file.stem}-draft.json")
    try:
        file.parent.mkdir(exist_ok=True)
        text = json.dumps(notes, indent=2, ensure_ascii=False)
        draft.write_text(text, encoding="utf-8")
        os.replace(draft, file)  # swap the finished page in, all at once
    except OSError as problem:
        print(f"Couldn't write {file.name}:", problem)


def list_in(notes, name):
    """Fetch a list from the notes, or an empty one if it isn't there."""
    found = notes.get(name)
    return found if isinstance(found, list) else []
