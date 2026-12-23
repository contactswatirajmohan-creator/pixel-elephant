"""The rules for ticking off habits. How they look is in habit_list.py."""

import diary
import safe_file

FILE = diary.FOLDER / "habits.json"


def today():
    return diary.now().date().isoformat()  # such as "2026-12-23"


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
