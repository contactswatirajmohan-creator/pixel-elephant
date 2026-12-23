"""The rules for luck: one small brave thing a day, doors, and the luck log."""

import random
from datetime import date, timedelta

import breakdown
import diary
import goals
import habits
import safe_file
import timeline as clock
from dares import BEHIND, DARES, FOR_GOALS

FILE = diary.FOLDER / "luck.json"
KINDS = {dare: kind for kind, dares in DARES.items() for dare in dares}
ANY_TIME = list(KINDS)  # these go with any goal
for ideas_for_goal in FOR_GOALS.values():
    KINDS.update(ideas_for_goal)
FOR_YOUR_GOALS = 0.5  # how often today's brave thing goes with a big goal
LOOK_BACK = 60  # days. Doors older than this aren't shown beside a good thing.
MOST_BEFORE = 3  # how many doors to show beside it


def read():
    """Everything about your luck, leaving out anything that makes no sense."""
    notes = safe_file.read(FILE)
    doors = [d for d in safe_file.list_in(notes, "doors") if is_door(d)]
    good = [g for g in safe_file.list_in(notes, "good things") if is_good_thing(g)]
    offered = [d for d in safe_file.list_in(notes, "offered") if d in KINDS]
    return {
        "day": notes.get("day"),
        "dare": notes.get("dare"),
        "offered": offered,
        "doors": doors,
        "good things": good,
        "asked": notes.get("asked"),
    }


def is_door(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("dare"), str)
        and isinstance(item.get("behind"), int)
        and is_day(item.get("day"))
    )


def is_good_thing(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), str)
        and isinstance(item.get("text"), str)
        and is_day(item.get("day"))
    )


def is_day(text):
    try:
        return bool(date.fromisoformat(text))
    except (TypeError, ValueError):
        return False


# --- One small brave thing ---


def for_today():
    """Today's brave thing, its kind, and whether you've done it."""
    notes = read()
    if notes["day"] != habits.today() or notes["dare"] not in KINDS:
        offer_another(notes)
    dare = notes["dare"]
    return {"name": dare, "kind": KINDS[dare], "done": is_open(notes)}


def offer_another(notes):
    """Pick one you haven't seen for a while."""
    yours = [idea["dare"] for idea in ideas() if idea["goals"]]
    fresh = [dare for dare in ANY_TIME + yours if dare not in notes["offered"]]
    if not fresh:  # you've seen them all, so start again
        notes["offered"] = [notes["dare"]]
        fresh = [dare for dare in ANY_TIME + yours if dare != notes["dare"]]
    fitting = [dare for dare in fresh if dare in yours]
    if fitting and random.random() < FOR_YOUR_GOALS:
        fresh = fitting
    offer(notes, random.choice(fresh))


def offer(notes, dare):
    notes["day"] = habits.today()
    notes["dare"] = dare
    notes["offered"].append(dare)
    safe_file.write(FILE, notes)


def ideas():
    """Every idea on its own card. The ones that go with your big goals come first."""
    fits = {}  # each idea, and the big goals it goes with
    for goal in goals.big_goals() + goals.life_goals():
        for dare in FOR_GOALS.get(breakdown.kind_of(goal), {}):
            fits.setdefault(dare, []).append(goal["name"])
    others = [dare for dare in ANY_TIME if dare not in fits]
    return [
        {"dare": dare, "kind": KINDS[dare], "goals": fits.get(dare, [])}
        for dare in [*fits, *others]
    ]


def choose(dare):
    """Make this today's brave thing. False if you've already done today's."""
    notes = read()
    if notes["day"] == habits.today() and is_open(notes):
        return False
    offer(notes, dare)
    return True


def swap():
    notes = read()
    if not is_open(notes):
        offer_another(notes)


def is_open(notes):
    """Did today's brave thing open a door?"""
    return any(door["day"] == habits.today() for door in notes["doors"])


def tick():
    """You did it, so a door opens. Or undo it. Returns True if it's now open."""
    notes = read()
    today = habits.today()
    if is_open(notes):
        notes["doors"] = [door for door in notes["doors"] if door["day"] != today]
        clock.take_out("brave", notes["dare"], today)
        opened = False
    else:
        behind = len(notes["doors"]) % len(BEHIND)
        door = {"dare": notes["dare"], "day": today, "behind": behind, "seen": False}
        notes["doors"].append(door)
        clock.add(today, "brave", notes["dare"])
        opened = True
    safe_file.write(FILE, notes)
    return opened


# --- Doors ---


def doors():
    """Every door you have opened, oldest first."""
    return read()["doors"]


def kind_of(door):
    return KINDS.get(door["dare"], "try")  # you may have changed the words since


def doors_this_month():
    month = habits.today()[:7]  # such as "2026-12"
    return [door for door in doors() if door["day"][:7] == month]


def behind(door):
    return BEHIND[door["behind"] % len(BEHIND)]


def has_new_door():
    return any(not door.get("seen") for door in doors())


def mark_as_seen():
    notes = read()
    for door in notes["doors"]:
        door["seen"] = True
    safe_file.write(FILE, notes)


# --- The luck log ---


def good_things():
    return read()["good things"]


def add_good_thing(text):
    if not text:
        return None
    notes = read()
    tag = diary.exact_now().isoformat()
    notes["good things"].append({"id": tag, "text": text, "day": habits.today()})
    safe_file.write(FILE, notes)
    return tag


def remove_good_thing(tag):
    notes = read()
    notes["good things"] = [g for g in notes["good things"] if g["id"] != tag]
    safe_file.write(FILE, notes)


def doors_before(thing):
    """The last few doors you had opened when this good thing happened."""
    day = date.fromisoformat(thing["day"])
    earliest = (day - timedelta(days=LOOK_BACK)).isoformat()
    before = [door for door in doors() if earliest <= door["day"] <= thing["day"]]
    return before[-MOST_BEFORE:]


def timeline():
    """Doors and good things together, newest first."""
    both = [("door", door["day"], door) for door in doors()]
    both += [("good", thing["day"], thing) for thing in good_things()]
    # On the same day, the door comes first, because it opened before the good thing
    both.sort(key=lambda item: (item[1], item[0] == "good"))
    return both[::-1]


def should_ask(monday):
    """Once a week, he asks if anything good has happened. Only if doors are open."""
    notes = read()
    return bool(notes["doors"]) and notes["asked"] != monday


def mark_as_asked(monday):
    notes = read()
    notes["asked"] = monday
    safe_file.write(FILE, notes)
