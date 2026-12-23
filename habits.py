"""The rules for ticking off habits. How they look is in habit_list.py."""

from datetime import date, timedelta

import about_you
import diary
import safe_file
import timeline

FILE = diary.FOLDER / "habits.json"
MOST = 8  # more than this is a second job
DAY_ENDS = 3  # at 3 AM, so a late night still counts for the day before


def today():
    """The day we are in, such as "2026-12-23"."""
    return (diary.now() - timedelta(hours=DAY_ENDS)).date().isoformat()


def yesterday():
    return (date.fromisoformat(today()) - timedelta(days=1)).isoformat()


def done_on(day):
    """The habits you ticked on this day."""
    return safe_file.list_in(page_for(safe_file.read(FILE), day), "done")


def page_for(book, day):
    page = book.get(day)
    return page if isinstance(page, dict) else {}


def tick(habit, all_habits, day=None):
    """Tick a habit, or untick it. Returns True if it is now ticked.

    It's for today, unless you say another day. A late tick has no time next to it,
    because nobody knows when you did it.
    """
    day = day or today()
    book = safe_file.read(FILE)
    done = safe_file.list_in(page_for(book, day), "done")
    if habit in done:
        done.remove(habit)
        timeline.take_out("habit", habit, day)
    else:
        done.append(habit)
        if day == today():
            timeline.add(day, "habit", habit)

    # Keep the day's full list too, so old days stay true if you change habits
    book[day] = {"habits": list(all_habits), "done": done}
    safe_file.write(FILE, book)
    return habit in done


def last_seven_days():
    """The past week, oldest day first. Each day has its habits and its ticks."""
    book = safe_file.read(FILE)
    week = []
    for days_ago in range(6, -1, -1):
        day = (date.fromisoformat(today()) - timedelta(days=days_ago)).isoformat()
        page = page_for(book, day)
        done = safe_file.list_in(page, "done")
        all_habits = safe_file.list_in(page, "habits")
        total = max(len(all_habits), len(done))
        week.append({"day": day, "done": done, "total": total})
    return week


def every_day():
    """Every day you've ticked something, and what you ticked."""
    book = safe_file.read(FILE)
    return [(day, safe_file.list_in(page_for(book, day), "done")) for day in book]


def this_week(monday):
    """What you did on each day from Monday to Sunday. None for days still to come."""
    book = safe_file.read(FILE)
    days = [date.fromisoformat(monday) + timedelta(days=n) for n in range(7)]
    return [
        safe_file.list_in(page_for(book, day.isoformat()), "done")
        if day.isoformat() <= today()
        else None
        for day in days
    ]


def add(name):
    """Start a new habit. False if you have it already, or if there's no room."""
    answers = about_you.read()
    mine = answers.get("habits") or []
    if not name or name in mine or len(mine) >= MOST:
        return False
    about_you.write({**answers, "habits": [*mine, name]})
    return True


def rename(old, new):
    """Better words for a habit. Its ticks keep up."""
    book = safe_file.read(FILE)
    for page in book.values():
        if isinstance(page, dict):
            for part in ("habits", "done"):
                names = safe_file.list_in(page, part)
                names = [new if name == old else name for name in names]
                page[part] = list(dict.fromkeys(names))  # no name twice
    safe_file.write(FILE, book)
    timeline.rename_habit(old, new)
