"""The rules for goals and steps. How they look is in goal_pages.py.

It's a chain. A task for a day can help a goal for the week, that can help a goal for
the month, and that can help a goal for the year. Up to three each, or none at all.
In this code, a goal for the year is "big", and a goal for the week is a "step" that
you picked for the week. What you want from life is on a note, on his wall.
"""

import uuid
from datetime import date, timedelta

import about_you
import diary
import habits
import months
import safe_file
import timeline
from clock_words import in_order

FILE = diary.FOLDER / "goals.json"
MOST_GOALS = 4  # more than this in a month is a wish list
MOST_STEPS = 6
MOST_BIG = 8
MOST_LIFE = 8
MOST_LINKS = 3  # how many bigger goals one thing can belong to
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


def find(tag):
    """The goal or step with this name tag, or None."""
    goals = read()
    items = goals + [step for goal in goals for step in goal["steps"]]
    return next((item for item in items if item["id"] == tag), None)


def on_the_map():
    """What you are working on, and what you finished this month."""
    month = months.this_month()
    goals = [g for g in read() if g["id"] != LOOSE and not g.get("waiting")]
    return [g for g in goals if not g.get("done") or g["done"][:7] == month]


def add_goal(name, big=None, month=None):
    """A goal for this month, or one that waits for a later month."""
    is_later = month is not None and month > months.this_month()
    others = waiting_for(month) if is_later else on_the_map()
    if not name or len(others) >= MOST_GOALS:
        return None
    goal = {"id": new_name_tag(), "name": name, "done": None, "steps": []}
    goal["bigs"] = [big] if big else []
    if is_later:
        goal["waiting"] = month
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
    here = [goal["id"] for goal in on_the_map()]
    unfinished = [goal["id"] for goal in on_the_map() if not goal.get("done")]
    steps = loose_steps()
    for goal in read():
        if goal["id"] == LOOSE:
            continue
        for step in goal["steps"]:
            homes = [goal["id"], *also(step)]
            wanted = here if step.get("done") else unfinished
            if any(home in wanted for home in homes):
                steps.append(step)
    return steps


def tick(tag):
    """Finish a goal or a step, or undo it. Returns True if it is now done."""
    is_done = change(tag, "done", lambda old: None if old else habits.today())
    timeline.take_out("step", tag)
    if is_done:
        timeline.add(habits.today(), "step", tag)
    return is_done


def plan_for_today(tag):
    """Put a step on today's list, or take it off again."""
    is_on = day_of(find(tag)) == habits.today()
    set_day(tag, None if is_on else habits.today())
    return not is_on


def day_of(step):
    """The day a step is for, or None. If that day has gone by, it's for today."""
    day = step.get("day")
    if step.get("today"):
        return habits.today()
    return max(day, habits.today()) if isinstance(day, str) else None


def set_day(tag, day):
    """Say which day a step is for. On that day, it joins today's list by itself."""
    is_now = day is not None and day <= habits.today()
    change(tag, "today", lambda old: is_now)
    change(tag, "day", lambda old: None if is_now else day)
    if day and day > habits.today():  # if it's in a week's plan, it goes to that week
        when = date.fromisoformat(day)
        monday = (when - timedelta(days=when.weekday())).isoformat()
        change(tag, "week", lambda old: monday if old else old)


def tasks_on(day):
    """Everything for this day, if it's today or one still to come."""
    if day == habits.today():
        return for_today()
    return in_order([s for s in live_steps() if day_of(s) == day]) if day else []


def by_day(steps):
    """The ones with a day come first, in order. The others can be any day."""
    return sorted(steps, key=lambda step: day_of(step) or "9")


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
    steps = [step for step in live_steps() if day_of(step) == today]
    return in_order([step for step in steps if step.get("done") in (None, today)])


def rename(tag, name):
    """Change the words of any goal, or a step."""
    if not name:
        return
    change(tag, "name", lambda old: name)
    if any(goal["id"] == tag for goal in big_goals()):
        change_big(tag, name=name)
    if any(goal["id"] == tag for goal in life_goals()):
        life = [{**g, "name": name} if g["id"] == tag else g for g in life_goals()]
        save_life(life)


# --- Belonging to more than one ---


def also(step):
    """The other goals that this step helps, besides the one it lives in."""
    return [tag for tag in safe_file.list_in(step, "also") if isinstance(tag, str)]


def steps_of(goal, everything=None):
    """Its own steps, and the ones it shares with other goals."""
    shared = []
    for other in everything if everything is not None else read():
        if other["id"] != goal["id"]:
            shared += [step for step in other["steps"] if goal["id"] in also(step)]
    return goal["steps"] + shared


def homes_of(tag):
    """Every goal that this step belongs to. Odds and ends don't count as one."""
    goals = read()
    known = [goal["id"] for goal in goals if goal["id"] != LOOSE]
    for goal in goals:
        for step in goal["steps"]:
            if step["id"] == tag:
                return [home for home in [goal["id"], *also(step)] if home in known]
    return []


def set_homes(tag, homes):
    """Say which goals a step belongs to.

    It lives in one of them, on that goal's stretch of road. The others share it.
    """
    goals = read()
    old = next(g for g in goals if any(step["id"] == tag for step in g["steps"]))
    step = next(step for step in old["steps"] if step["id"] == tag)
    old["steps"].remove(step)
    by_tag = {goal["id"]: goal for goal in goals}
    places = [home for home in homes if home in by_tag and home != LOOSE]
    if old["id"] in places:
        home = old["id"]
    else:
        roomy = [p for p in places if len(by_tag[p]["steps"]) < MOST_STEPS]
        home = roomy[0] if roomy else LOOSE
    if home not in by_tag:
        by_tag[LOOSE] = {"id": LOOSE, "name": LOOSE, "done": None, "steps": []}
        goals.append(by_tag[LOOSE])
    step["also"] = [place for place in places if place != home]
    by_tag[home]["steps"].append(step)
    write(goals)


def unlink(tag, goal_id):
    """This goal doesn't need that step any more, but another one still does."""
    set_homes(tag, [home for home in homes_of(tag) if home != goal_id])


# --- What a task or a habit is for ---
# They help a goal for the week. week.py knows which goals those are.


def helps(task):
    """The name tags of the week's goals that this task helps."""
    return [tag for tag in safe_file.list_in(task, "helps") if isinstance(tag, str)]


def set_helps(tag, tags):
    change(tag, "helps", lambda old: tags)


def habit_links():
    links = safe_file.read(FILE).get("habit goals")
    return links if isinstance(links, dict) else {}


def set_habit_homes(name, tags):
    save(**{"habit goals": {**habit_links(), name: tags}})


def rename_habit(old, new):
    """Better words for a habit. What it's for comes along."""
    links = habit_links()
    if old in links:
        links[new] = links.pop(old)
        save(**{"habit goals": links})


# --- Waiting for a later month ---


def waiting():
    return [goal for goal in read() if months.is_month(goal.get("waiting"))]


def waiting_for(month):
    """What waits for this month. Late ones wait for room in the month we're in."""
    now = months.this_month()
    return [g for g in waiting() if max(g["waiting"], now) == month]


def wait_until(tag, month):
    """Move a goal to another month. False if that month is full."""
    is_now = month <= months.this_month()
    others = on_the_map() if is_now else waiting_for(month)
    if len([goal for goal in others if goal["id"] != tag]) >= MOST_GOALS:
        return False
    change(tag, "waiting", lambda old: None if is_now else month)
    return True


def welcome():
    """Bring in the goals whose month has come, while there's room for them."""
    arrived = []
    for goal in waiting_for(months.this_month()):
        if wait_until(goal["id"], months.this_month()):
            arrived.append(goal["name"])
    return arrived


def squares(month):
    """For the calendar: every goal in this month, and whether it's done."""
    goals = waiting_for(month)
    if month == months.this_month():
        goals = on_the_map() + goals
    elif month < months.this_month():
        goals = [goal for goal in read() if (goal.get("done") or "")[:7] == month]
    return [bool(goal.get("done")) for goal in goals][:MOST_GOALS]


# --- What you want from life ---


def life_goals():
    found = safe_file.list_in(safe_file.read(FILE), "life")
    return [goal for goal in found if makes_sense(goal)]


def save_life(life):
    """Keep them here, and keep your answers from the first meeting in step."""
    save(life=life)
    about_you.write({**about_you.read(), "goals": [goal["name"] for goal in life]})


def start_life(names):
    """The first time, take them from what you told him. True if it just did.

    In an older file they were your big goals. Those move to the note as they are,
    with their name tags, so moving one to the year brings its pieces along.
    """
    notes = safe_file.read(FILE)
    if "life" in notes:
        return False
    if "big" in notes:
        safe_file.write(FILE.with_name("goals-before-the-year.json"), notes)
        save(life=big_goals(), big=[])
    else:
        life = [{"id": new_name_tag(), "name": name} for name in names]
        save(life=life, big=[])
    return True


def match_life(names):
    """You changed your answers, so change the note to fit."""
    life = life_goals()
    known = [goal["name"] for goal in life]
    new = [name for name in names if name not in known]
    gone = [goal for goal in life if goal["name"] not in names]
    if len(new) == 1 and len(gone) == 1:  # the same goal, in better words
        rename(gone[0]["id"], new[0])
        return
    for goal in gone:
        put_away(goal["id"])
    for name in new:
        add_life(name)


def add_life(name):
    life = life_goals()
    if not name or len(life) >= MOST_LIFE:
        return None
    goal = {"id": new_name_tag(), "name": name}
    save_life(life + [goal])
    return goal["id"]


def set_lives(tag, lives):
    change_big(tag, lives=lives)


def move_to_year(tag):
    """From the note to the year. False if the year is full."""
    if len(big_goals()) >= MOST_BIG:
        return False
    goal = next(goal for goal in life_goals() if goal["id"] == tag)
    save(big=[*big_goals(), goal])
    save_life([goal for goal in life_goals() if goal["id"] != tag])
    return True


def move_to_life(tag):
    """From the year to the note. False if the note is full."""
    if len(life_goals()) >= MOST_LIFE:
        return False
    goal = next(goal for goal in big_goals() if goal["id"] == tag)
    goal = {what: goal[what] for what in goal if what != "lives"}
    save_life([*life_goals(), goal])
    save(big=[goal for goal in big_goals() if goal["id"] != tag])
    return True


# --- Goals for the year ---


def big_goals():
    found = safe_file.list_in(safe_file.read(FILE), "big")
    return [goal for goal in found if makes_sense(goal)]


def add_big(name):
    big = big_goals()
    if not name or len(big) >= MOST_BIG:
        return None
    goal = {"id": new_name_tag(), "name": name}
    save(big=big + [goal])
    return goal["id"]


def change_big(tag, **changes):
    save(big=[{**g, **changes} if g["id"] == tag else g for g in big_goals()])


def big_tags(goal):
    """The name tags of its big goals. An older file has only one, called "big"."""
    if isinstance(goal.get("bigs"), list):
        return [tag for tag in goal["bigs"] if isinstance(tag, str)]
    return [goal["big"]] if isinstance(goal.get("big"), str) else []


def pieces_of(tag):
    """Every goal that was ever a piece of this one, finished or not."""
    return [goal for goal in read() if tag in big_tags(goal)]


def set_bigs(tag, bigs):
    change(tag, "bigs", lambda old: bigs)


def make_big(tag):
    """This was never a goal for one month. Its steps stay, as a first piece."""
    goal = next(goal for goal in read() if goal["id"] == tag)
    same = [b["id"] for b in big_goals() if b["name"] == goal["name"]]
    big = same[0] if same else add_big(goal["name"])
    if big is None:
        return None
    if steps_of(goal):
        set_bigs(tag, [big])
        rename(tag, FIRST_PIECE)
    else:
        write([goal for goal in read() if goal["id"] != tag])
    return big


# --- Put away ---
# Nothing you wrote is ever deleted by one click. It goes here, and can come back.


def away():
    found = safe_file.list_in(safe_file.read(FILE), "away")
    return [a for a in found if isinstance(a, dict) and makes_sense(a.get("item"))]


def keep_habit(name):
    """A habit you've stopped. Its old ticks stay in the diary."""
    item = {"id": new_name_tag(), "name": name}
    save(away=[{"what": "habit", "item": item, "day": habits.today()}, *away()])


def put_away(tag):
    """Take any goal, or a step, off the page, and keep it safe."""
    for goal in read():
        if goal["id"] == tag:  # the steps it shares stay with the other goals
            for step in goal["steps"]:
                if len(homes_of(step["id"])) > 1:
                    unlink(step["id"], tag)
    kept = away()

    def keep(what, item, where=None):
        note = {"what": what, "item": item, "from": where, "day": habits.today()}
        kept.insert(0, note)

    big, life = big_goals(), life_goals()
    goals = read()
    for what, group in (("big", big), ("life", life)):
        for goal in group:
            if goal["id"] == tag:
                keep(what, goal)
    for goal in goals:
        if goal["id"] == tag:
            keep("goal", goal)
        for step in goal["steps"]:
            if step["id"] == tag:
                keep("step", step, goal["id"])
        goal["steps"] = [step for step in goal["steps"] if step["id"] != tag]
    save(away=kept, goals=[goal for goal in goals if goal["id"] != tag])
    if any(goal["id"] == tag for goal in big):
        save(big=[goal for goal in big if goal["id"] != tag])
    if any(goal["id"] == tag for goal in life):
        save_life([goal for goal in life if goal["id"] != tag])


def bring_back(tag):
    """Put it back where it was. False if there's no room for it now."""
    note = next(a for a in away() if a["item"]["id"] == tag)
    item = note["item"]
    if note["what"] == "big":
        if len(big_goals()) >= MOST_BIG:
            return False
        save(big=big_goals() + [item])
    elif note["what"] == "life":
        if len(life_goals()) >= MOST_LIFE:
            return False
        save_life(life_goals() + [item])
    elif note["what"] == "habit":
        answers = about_you.read()
        mine = answers.get("habits") or []
        if len(mine) >= habits.MOST:
            return False
        if item["name"] not in mine:
            about_you.write({**answers, "habits": [*mine, item["name"]]})
    elif note["what"] == "goal":
        others = waiting_for(item["waiting"]) if item.get("waiting") else on_the_map()
        if not item.get("done") and len(others) >= MOST_GOALS:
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


def start_fresh():
    """Every goal and task goes in the drawer together, and you begin again.

    Habits, coins, lanterns and the story stay. There's a copy of the file as well.
    """
    notes = safe_file.read(FILE)
    stamp = diary.now().isoformat()
    copy = f"goals-before-{stamp[:16].replace(':', '-')}.json"
    safe_file.write(FILE.with_name(copy), notes)
    kept = [("life", goal, None) for goal in life_goals()]
    kept += [("big", goal, None) for goal in big_goals()]
    kept += [("goal", goal, None) for goal in read() if goal["id"] != LOOSE]
    kept += [("step", step, LOOSE) for step in loose_steps()]
    day = habits.today()
    drawer = [
        {"what": what, "item": item, "from": home, "day": day, "fresh": stamp}
        for what, item, home in kept
    ]
    loose = {"id": LOOSE, "name": LOOSE, "done": None, "steps": []}
    save(away=[*drawer, *away()], goals=[loose], big=[])
    save_life([])


def fresh_starts():
    """When you started again, and how many things went in the drawer each time."""
    found = {}
    for note in away():
        if note.get("fresh"):
            found[note["fresh"]] = found.get(note["fresh"], 0) + 1
    return found


def undo_fresh(stamp):
    """Bring all of it back. True if there was room for everything."""
    tags = [note["item"]["id"] for note in away() if note.get("fresh") == stamp]
    return all([bring_back(tag) for tag in tags])


def forget_away():
    """The only thing that really deletes. It asks you twice first."""
    save(away=[])
