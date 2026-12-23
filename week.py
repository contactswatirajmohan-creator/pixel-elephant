"""The rules for planning your week. How it looks is in map_window.py."""

from datetime import date, timedelta

import about_you
import goals
import habits
import safe_file
import story

MOST = 7  # one a day is already ambitious


def monday():
    """The Monday that this week began on, such as "2026-12-21"."""
    today = date.fromisoformat(habits.today())
    return (today - timedelta(days=today.weekday())).isoformat()


def in_words():
    """Such as "21 to 27 December"."""
    first = date.fromisoformat(monday())
    last = first + timedelta(days=6)
    start = str(first.day)
    if first.month != last.month:
        start = f"{first.day} {first.strftime('%B')}"
    return f"{start} to {last.day} {last.strftime('%B')}"


def plan():
    """The steps you picked for this week, finished or not."""
    return [step for step in goals.live_steps() if step.get("week") == monday()]


def is_left_over(step):
    """You picked it for an earlier week, and it's still waiting."""
    picked = step.get("week")
    return bool(picked) and picked < monday() and not step.get("done")


def pick(tag):
    """Put a step in this week, or take it out. False if the week is full."""
    picked = [step["id"] for step in plan()]
    if tag not in picked and len(picked) >= MOST:
        return False
    goals.change(tag, "week", lambda old: None if old == monday() else monday())
    return True


def finish_step(tag):
    """Tick a step, or undo it. Returns what happened, and if it won a page."""
    if not goals.tick(tag):
        return "undone", False
    # Steps on the road turn up scenes. Odds and ends turn up clues.
    found = story.pay(tag, "clue" if goals.is_loose(tag) else "scene")
    steps = plan()
    is_in_plan = any(step["id"] == tag for step in steps)
    if is_in_plan and all(step.get("done") for step in steps):
        if story.pay(f"week {monday()}", "clue"):
            found = True
        return "week done", found
    return "step done", found


# --- What a task or a habit is for: a goal for this week ---


def is_goal(tag):
    """Did you pick this for the week? Then it isn't only a task for one day."""
    return any(step["id"] == tag for step in plan())


def homes_of(task):
    """The week's goals that this task is for, even if that week has gone by."""
    found = [goals.find(tag) for tag in goals.helps(task)]
    return [goal for goal in found if goal]


def bigger_than(task):
    """One link up the chain. A goal for the week is for a goal for the month."""
    if is_goal(task["id"]):
        return goals.live_homes(task["id"])
    return homes_of(task) or goals.live_homes(task["id"])


def habit_homes(name):
    """The week's goals that this habit is for. A new week is a new question."""
    tags = safe_file.list_in(goals.habit_links(), name)
    return [step for step in plan() if step["id"] in tags]


def choices(linked=(), but=None):
    """The goals for this week that aren't finished, and any that it's for already."""
    now = [s for s in plan() if s["id"] != but and not s.get("done")]
    return now + [goal for goal in linked if goal not in now]


def tasks_for(tag):
    """The tasks that help this goal for the week."""
    return [task for task in goals.live_steps() if tag in goals.helps(task)]


def habits_for(tag):
    """The habits that help this goal for the month or the year, through the week."""
    found = []
    for name in about_you.read().get("habits") or []:
        months = [m for step in habit_homes(name) for m in goals.live_homes(step["id"])]
        if any(tag == month["id"] or tag in goals.big_tags(month) for month in months):
            found.append(name)
    return found


def add(name):
    """A new goal for this week. None if the week is full."""
    if not name or len(plan()) >= MOST:
        return None
    tag = goals.add_loose(name)
    pick(tag)
    return tag
