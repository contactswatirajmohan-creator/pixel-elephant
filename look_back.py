"""Adds up a week or a month: your habits, and what you finished for your goals.

Nothing new is saved for this. It only reads the diary of ticks that habits.py
keeps, and the dates that goals.py writes down when you finish something.
"""

from datetime import date, timedelta

import about_you
import goals
import habits
import months
import safe_file


def is_day(text):
    try:
        return date.fromisoformat(text).isoformat() == text
    except (TypeError, ValueError):
        return False


def diary_of_ticks():
    """Every day that has a page, and what was on it. Odd pages are left out."""
    book = safe_file.read(habits.FILE)
    return {
        day: {part: words_in(page, part) for part in ("habits", "done")}
        for day, page in book.items()
        if is_day(day) and isinstance(page, dict)
    }


def words_in(page, part):
    return [name for name in safe_file.list_in(page, part) if isinstance(name, str)]


def add_days(day, by):
    return (date.fromisoformat(day) + timedelta(days=by)).isoformat()


def monday_of(day):
    return add_days(day, -date.fromisoformat(day).weekday())


def last_day(month):
    return add_days(f"{months.after(month)}-01", -1)


def mondays_in(month):
    """The Monday of every week that touches this month."""
    monday = monday_of(f"{month}-01")
    found = []
    while monday <= last_day(month):
        found.append(monday)
        monday = add_days(monday, 7)
    return found


def days_between(first, last):
    """Each day, with what you ticked. "part" is how much of it you did.

    It's None for days that haven't come yet, and for the days before you began.
    Those aren't days that you missed. They were never yours to miss.
    """
    book = diary_of_ticks()
    began = min(book, default=habits.today())
    mine = about_you.read().get("habits") or []
    found = []
    day = first
    while day <= last:
        page = habits.page_for(book, day)
        done = safe_file.list_in(page, "done")
        there = safe_file.list_in(page, "habits")
        if day == habits.today() or not there:
            there = mine  # you may have added one since you last ticked
        total = max(len(there), len(done))
        counts = began <= day <= habits.today()
        part = len(done) / total if counts and total else None
        found.append({"day": day, "done": done, "total": total, "part": part})
        day = add_days(day, 1)
    return found


def week_from(monday):
    return days_between(monday, add_days(monday, 6))


def add_up(days):
    """How many ticks there were, and how many there could have been."""
    real = [day for day in days if day["part"] is not None]
    return sum(len(day["done"]) for day in real), sum(day["total"] for day in real)


def month_part(month):
    """How much of this month you've done so far, or None if there's nothing to show."""
    done, total = add_up(days_between(f"{month}-01", last_day(month)))
    return done / total if total else None


def habits_in(first, last):
    """Each habit, on how many days you did it, and how many days it was there.

    A habit starts to count on the day it first turns up in the diary. One that
    you've put away stops counting on the last day it was there.
    """
    book = diary_of_ticks()
    mine = about_you.read().get("habits") or []
    days = {name: [] for name in mine}  # every day that this habit was on the list
    ticks = {}
    for day in sorted(book):
        done = safe_file.list_in(book[day], "done")
        for name in dict.fromkeys([*safe_file.list_in(book[day], "habits"), *done]):
            days.setdefault(name, []).append(day)
            if name in done and first <= day <= last:
                ticks[name] = ticks.get(name, 0) + 1
    found = []
    for name, there in days.items():
        start = max(there[0] if there else habits.today(), first)
        is_mine = name in mine or not there
        end = min(habits.today() if is_mine else there[-1], last)
        if start <= end:
            total = (date.fromisoformat(end) - date.fromisoformat(start)).days + 1
            found.append((name, ticks.get(name, 0), total))
    return found


def habits_on(day):
    """The habits that were on the list that day, and any others that you ticked."""
    page = habits.page_for(diary_of_ticks(), day)
    there = safe_file.list_in(page, "habits")
    if day == habits.today() or not there:
        there = about_you.read().get("habits") or []
    return list(dict.fromkeys([*there, *safe_file.list_in(page, "done")]))


def finished(first, last):
    """The steps and goals you finished between two days, oldest first."""
    return sorted(finished_by_tag(first, last).values())


def finished_by_tag(first, last):
    found = {}  # by name tag, in case a step turns up twice
    drawer = [note["item"] for note in goals.away() if note["what"] == "goal"]
    steps = [note["item"] for note in goals.away() if note["what"] == "step"]
    drawer.append({"id": goals.LOOSE, "steps": steps})
    for goal in goals.read() + drawer:  # you did it, wherever it is now
        things = [(step, False) for step in safe_file.list_in(goal, "steps")]
        if goal["id"] != goals.LOOSE:
            things.append((goal, True))
        for thing, is_goal in things:
            day = thing.get("done")
            if is_day(day) and first <= day <= last:
                found[thing["id"]] = (day, thing["name"], is_goal)
    return found


def goals_in(month):
    """Each goal of a month, and how far along it was when the month ended."""
    last = last_day(month)

    def done_by_then(thing):
        return is_day(thing.get("done")) and thing["done"] <= last

    everything = goals.read()
    if month == months.this_month():
        here = goals.on_the_map()
    else:
        here = [g for g in everything if g["id"] != goals.LOOSE and moved(g, month)]
    found = []
    for goal in here:
        steps = goals.steps_of(goal, everything)
        reached = done_by_then(goal)
        done = sum(1 for step in steps if reached or done_by_then(step))
        found.append((goal["name"], done, len(steps), reached))
    return found


def moved(goal, month):
    """Did you finish this goal, or any step of it, in this month?"""
    things = [goal, *goals.steps_of(goal)]
    return any(str(thing.get("done") or "")[:7] == month for thing in things)
