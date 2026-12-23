"""The rules for goals and steps. How they look is in goal_pages.py.

It's a funnel. Your big goals are at the top. Pieces of them become goals for the
month, those are made of steps, and steps go into your week and then your day.
"""

import uuid

import about_you
import diary
import habits
import safe_file

FILE = diary.FOLDER / "goals.json"
MOST_GOALS = 4  # more than this in a month is a wish list
MOST_STEPS = 6
MOST_BIG = 8
FIRST_PIECE = "First steps"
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
    save(goals=goals)


def save(**parts):
    """Change some parts of the file, and leave the others alone."""
    safe_file.write(FILE, {**safe_file.read(FILE), **parts})


def new_name_tag():
    """A label nobody else has, so that two steps can share the same words."""
    return uuid.uuid4().hex


def on_the_map():
    """What you are working on, and what you finished this month."""
    month = habits.today()[:7]  # such as "2026-12"
    goals = [goal for goal in read() if goal["id"] != LOOSE]
    return [g for g in goals if not g.get("done") or g["done"][:7] == month]


def add_goal(name, big=None):
    if not name or len(on_the_map()) >= MOST_GOALS:
        return None
    goal = {"id": new_name_tag(), "name": name, "done": None, "steps": [], "big": big}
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


def rename(tag, name):
    """Change the words of a big goal, a goal or a step."""
    if not name:
        return
    change(tag, "name", lambda old: name)
    if any(goal["id"] == tag for goal in big_goals()):
        change_big(tag, name=name)


def count(goals):
    """How many steps are done, and how many there are. For the progress bars."""
    done = total = 0
    for goal in goals:
        steps = len(goal["steps"])
        finished = sum(1 for step in goal["steps"] if step.get("done"))
        if goal.get("done"):  # you got there, so whatever was left doesn't matter
            steps = finished = max(steps, 1)
        done += finished
        total += steps
    return done, total


# --- Big goals ---


def big_goals():
    found = safe_file.list_in(safe_file.read(FILE), "big")
    return [goal for goal in found if makes_sense(goal)]


def save_big(big):
    """Keep them here, and keep your answers from the first meeting in step."""
    save(big=big)
    about_you.write({**about_you.read(), "goals": [goal["name"] for goal in big]})


def start_big(names):
    """The first time, take them from what you told him. True if it just did."""
    if "big" in safe_file.read(FILE):
        return False
    big = [{"id": new_name_tag(), "name": name} for name in names]
    goals = read()
    for goal in goals:
        same = [b["id"] for b in big if b["name"] == goal["name"]]
        goal["big"] = same[0] if same else goal.get("big")
    save(big=big, goals=goals)
    return True


def match_big(names):
    """You changed your answers, so change the big goals to fit."""
    big = big_goals()
    known = [goal["name"] for goal in big]
    new = [name for name in names if name not in known]
    gone = [goal for goal in big if goal["name"] not in names]
    if len(new) == 1 and len(gone) == 1:  # the same goal, in better words
        rename(gone[0]["id"], new[0])
        return
    for goal in gone:
        put_away(goal["id"])
    for name in new:
        add_big(name)


def add_big(name):
    big = big_goals()
    if not name or len(big) >= MOST_BIG:
        return None
    goal = {"id": new_name_tag(), "name": name}
    save_big(big + [goal])
    return goal["id"]


def change_big(tag, **changes):
    save_big([{**g, **changes} if g["id"] == tag else g for g in big_goals()])


def big_of(goal):
    """The big goal that this one is a piece of, or None."""
    return next((b for b in big_goals() if b["id"] == goal.get("big")), None)


def pieces_of(tag):
    """Every goal that was ever a piece of this one, finished or not."""
    return [goal for goal in read() if goal.get("big") == tag]


def move_under(tag, big):
    change(tag, "big", lambda old: big)


def make_big(tag):
    """This was never a goal for one month. Its steps stay, as a first piece."""
    goal = next(goal for goal in read() if goal["id"] == tag)
    same = [b["id"] for b in big_goals() if b["name"] == goal["name"]]
    big = same[0] if same else add_big(goal["name"])
    if big is None:
        return None
    if goal["steps"]:
        move_under(tag, big)
        rename(tag, FIRST_PIECE)
    else:
        write([goal for goal in read() if goal["id"] != tag])
    return big


# --- Put away ---
# Nothing you wrote is ever deleted by one click. It goes here, and can come back.


def away():
    found = safe_file.list_in(safe_file.read(FILE), "away")
    return [a for a in found if isinstance(a, dict) and makes_sense(a.get("item"))]


def put_away(tag):
    """Take a big goal, a goal or a step off the page, and keep it safe."""
    kept = away()

    def keep(what, item, where=None):
        note = {"what": what, "item": item, "from": where, "day": habits.today()}
        kept.insert(0, note)

    big = big_goals()
    goals = read()
    for goal in big:
        if goal["id"] == tag:
            keep("big", goal)
    for goal in goals:
        if goal["id"] == tag:
            keep("goal", goal)
        for step in goal["steps"]:
            if step["id"] == tag:
                keep("step", step, goal["id"])
        goal["steps"] = [step for step in goal["steps"] if step["id"] != tag]
    save(away=kept, goals=[goal for goal in goals if goal["id"] != tag])
    if any(goal["id"] == tag for goal in big):
        save_big([goal for goal in big if goal["id"] != tag])


def bring_back(tag):
    """Put it back where it was. False if there's no room for it now."""
    note = next(a for a in away() if a["item"]["id"] == tag)
    item = note["item"]
    if note["what"] == "big":
        if len(big_goals()) >= MOST_BIG:
            return False
        save_big(big_goals() + [item])
    elif note["what"] == "goal":
        if not item.get("done") and len(on_the_map()) >= MOST_GOALS:
            return False
        write(read() + [item])
    else:
        goals = read()
        home = next((goal for goal in goals if goal["id"] == note["from"]), None)
        is_full = home and home["id"] != LOOSE and len(home["steps"]) >= MOST_STEPS
        if home is None or is_full:
            return False
        home["steps"].append(item)
        write(goals)
    save(away=[a for a in away() if a["item"]["id"] != tag])
    return True


def forget_away():
    """The only thing that really deletes. It asks you twice first."""
    save(away=[])
