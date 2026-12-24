"""The rules for planning your week. How it looks is in map_window.py."""

from datetime import date, timedelta

import goals
import habits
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


def is_goal(tag):
    """Did you pick this for the week? Then it isn't only a task for one day."""
    return any(step["id"] == tag for step in plan())


def tasks_for(tag):
    """The tasks that help this goal for the week."""
    return [task for task in goals.live_steps() if tag in goals.helps(task)]


def add(name):
    """A new goal for this week. None if the week is full."""
    if not name or len(plan()) >= MOST:
        return None
    tag = goals.add_loose(name)
    pick(tag)
    return tag
