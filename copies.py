"""Keeps a copy of what you wrote, once a day, in case something goes wrong."""

import shutil

import diary
import habits

FOLDER = diary.FOLDER / "copies"
FILES = ("goals.json", "about-you.json", "habits.json", "luck.json")
KEEP = 14  # days


def make():
    """Copy today's files, unless that's been done. Then let the oldest go."""
    folder = FOLDER / habits.today()
    if folder.exists():
        return
    try:
        folder.mkdir(parents=True)
        for name in FILES:
            if (diary.FOLDER / name).exists():
                shutil.copy2(diary.FOLDER / name, folder / name)
        days = sorted(place for place in FOLDER.iterdir() if place.is_dir())
        for old in days[:-KEEP]:
            shutil.rmtree(old)
    except OSError as problem:
        print("Couldn't make today's copy:", problem)
