"""The rules for goals and steps. How they look is in map_window.py."""

import diary
import habits
import safe_file

FILE = diary.FOLDER / "goals.json"
MOST_GOALS = 4  # more than this in a month is a wish list
MOST_STEPS = 6
LOOSE = "odds and ends"  # a hidden goal, for things that belong to no goal


def read():
    """All your goals, leaving out anything that makes no sense."""
    found = safe_file.list_in(safe_file.read(FILE), "goals")
    goals = [item for item in found if makes_sense(item)]
    for goal in goals:
        goal["steps"] = [s for s in safe_file.list_in(goal, "steps") if makes_sense(s)]
    return goals


def makes_sense(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), str)
        and isinstance(item.get("name"), str)
    )


def write(goals):
    safe_file.write(FILE, {"goals": goals})


def new_name_tag():
    """A label nobody else has, so that two steps can share the same words."""
    return diary.exact_now().isoformat()


def on_the_map():
    """What you are working on, and what you finished this month."""
    month = habits.today()[:7]  # such as "2026-12"
    goals = [goal for goal in read() if goal["id"] != LOOSE]
    return [g for g in goals if not g.get("done") or g["done"][:7] == month]


def add_goal(name):
    if not name or len(on_the_map()) >= MOST_GOALS:
        return None
    goal = {"id": new_name_tag(), "name": name, "done": None, "steps": []}
    write(read() + [goal])
    return goal["id"]


def add_step(goal_id, name):
    goals = read()
    for goal in goals:
        if goal["id"] == goal_id and name and len(goal["steps"]) < MOST_STEPS:
            step = {"id": new_name_tag(), "name": name, "done": None, "today": False}
            goal["steps"].append(step)
            write(goals)
            return step["id"]
    return None


def add_loose(name):
    """Something to do that isn't part of a goal, such as "call the dentist"."""
    if not name:
        return None
    goals = read()
    if not any(goal["id"] == LOOSE for goal in goals):
        goals.append({"id": LOOSE, "name": LOOSE, "done": None, "steps": []})
    step = {"id": new_name_tag(), "name": name, "done": None, "today": False}
    next(goal for goal in goals if goal["id"] == LOOSE)["steps"].append(step)
    write(goals)
    return step["id"]


def loose_steps():
    return [step for goal in read() if goal["id"] == LOOSE for step in goal["steps"]]


def is_loose(tag):
    return any(step["id"] == tag for step in loose_steps())


def live_steps():
    """Every step that still matters. Finishing a goal lets its last steps go."""
    steps = loose_steps()
    for goal in on_the_map():
        steps += [s for s in goal["steps"] if s.get("done") or not goal.get("done")]
    return steps


def remove(tag):
    """Take a goal or a step off the map."""
    goals = [goal for goal in read() if goal["id"] != tag]
    for goal in goals:
        goal["steps"] = [step for step in goal["steps"] if step["id"] != tag]
    write(goals)


def tick(tag):
    """Finish a goal or a step, or undo it. Returns True if it is now done."""
    return change(tag, "done", lambda old: None if old else habits.today())


def plan_for_today(tag):
    """Put a step on today's list, or take it off again."""
    return change(tag, "today", lambda old: not old)


def change(tag, what, how):
    goals = read()
    for item in goals + [step for goal in goals for step in goal["steps"]]:
        if item["id"] == tag:
            item[what] = how(item.get(what))
            write(goals)
            return bool(item[what])
    return False


def for_today():
    """Steps on today's list. An unfinished one stays until you do it."""
    today = habits.today()
    steps = live_steps()
    return [s for s in steps if s.get("today") and s.get("done") in (None, today)]
