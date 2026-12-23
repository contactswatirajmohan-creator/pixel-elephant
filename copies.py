"""Keeps a copy of what you wrote, every day, in case something goes wrong."""

import shutil

import diary
import habits

FOLDER = diary.FOLDER / "copies"
FILES = (
    "goals.json",
    "about-you.json",
    "habits.json",
    "luck.json",
    "letters.json",
    "coins.json",
    "world.json",
    "timeline.json",
    "my-books.json",
    "park.json",
)
KEEP = 14  # days
SHRUNK = 0.8  # if a file is suddenly smaller than this, keep the older copy as well


def make():
    """Bring today's copies up to date. Then let the oldest day go."""
    folder = FOLDER / habits.today()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        for name in FILES:
            copy(diary.FOLDER / name, folder / name)
        days = sorted(place for place in FOLDER.iterdir() if place.is_dir())
        for old in days[:-KEEP]:
            shutil.rmtree(old)
    except OSError as problem:
        print("Couldn't make today's copy:", problem)


def copy(original, kept):
    if not original.exists():
        return
    if kept.exists():
        new, old = original.stat(), kept.stat()
        if new.st_mtime_ns == old.st_mtime_ns:
            return  # nothing has changed
        fuller = kept.with_name(f"fuller-{kept.name}")
        if new.st_size < SHRUNK * old.st_size and not (
            fuller.exists() and fuller.stat().st_size > old.st_size
        ):
            kept.replace(fuller)
    shutil.copy2(original, kept)
