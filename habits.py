"""The rules for ticking off habits. How they look is in habit_list.py."""

from datetime import date, timedelta

import diary
import safe_file

FILE = diary.FOLDER / "habits.json"
DAY_ENDS = 3  # at 3 AM, so a late night still counts for the day before


def today():
    """The day we are in, such as "2026-12-23"."""
    return (diary.now() - timedelta(hours=DAY_ENDS)).date().isoformat()


def done_on(day):
    """The habits you ticked on this day."""
    return safe_file.list_in(page_for(safe_file.read(FILE), day), "done")


def page_for(book, day):
    page = book.get(day)
    return page if isinstance(page, dict) else {}


def tick(habit, all_habits):
    """Tick a habit for today, or untick it. Returns True if it is now ticked."""
    book = safe_file.read(FILE)
    done = safe_file.list_in(page_for(book, today()), "done")
    if habit in done:
        done.remove(habit)
    else:
        done.append(habit)

    # Keep the day's full list too, so old days stay true if you change habits
    book[today()] = {"habits": list(all_habits), "done": done}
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
