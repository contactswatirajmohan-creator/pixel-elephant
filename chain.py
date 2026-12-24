"""The chain of goals: life, year, month, week, day. What belongs to what.

goals.py keeps every goal and what it's for. This file puts them all on one tree, with
the biggest at the top. A thing can be for anything bigger than itself. It doesn't have
to be the very next size up, because some months are simply for your life.
"""

import about_you
import goals
import habits
import months
import week

LEVELS = ("life", "year", "month", "week", "day")
WORDS = {  # what each size is called when there's one of them
    "life": "life goal",
    "year": "goal for the year",
    "month": "goal for the month",
    "week": "goal for the week",
    "day": "task",
    "habit": "habit",
}
SHORT = {
    "life": "life goal",
    "year": "year goal",
    "month": "month goal",
    "week": "week goal",
    "day": "task",
}
HEADINGS = {
    "life": "What you want from life",
    "year": "Goals for the year",
    "month": "Goals for a month",
    "week": "Goals for this week",
}
HABIT = "habit "  # goes in front of a habit's name, to make its name tag


def size_of(level):
    """0 is the biggest. A habit is as small as a task."""
    return LEVELS.index("day" if level == "habit" else level)


def below(level):
    """The next size down, or None if it can't get any smaller."""
    return LEVELS[size_of(level) + 1] if size_of(level) < size_of("day") else None


def everything():
    """Every goal, task and habit, by its name tag. "for" is what it belongs to."""
    found = {}

    def add(level, item, tags, about=""):
        found[item["id"]] = {
            "id": item["id"],
            "name": item["name"],
            "level": level,
            "done": item.get("done"),
            "about": about,
            "item": item,
            "tags": tags,
        }

    for goal in goals.life_goals():
        add("life", goal, [])
    for goal in goals.big_goals():
        add("year", goal, goals.safe_file.list_in(goal, "lives"))
    kept = goals.read()
    for goal in kept:
        if goal["id"] != goals.LOOSE:
            waits = goal.get("waiting")
            about = f"in {months.name(waits)}" if waits else ""
            add("month", goal, goals.big_tags(goal), about)
    for goal in kept:
        home = [] if goal["id"] == goals.LOOSE else [goal["id"]]
        for step in goal["steps"]:
            tags = [*home, *goals.also(step), *goals.helps(step)]
            level, about = level_of_step(step, bool(home or goals.also(step)))
            add(level, step, tags, about)
    for name, tags in goals.habit_links().items():
        if name in (about_you.read().get("habits") or []):
            add("habit", {"id": HABIT + name, "name": name}, tags)
    for thing in found.values():
        tags = thing.pop("tags")
        thing["for"] = [tag for tag in tags if is_bigger(tag, thing, found)]
    return found


def level_of_step(step, has_month):
    """A step is for the week once you've picked it. Until then, a task has a day."""
    picked, day = step.get("week"), goals.day_of(step)
    if picked:
        return "week", "" if picked >= week.monday() else "from an earlier week"
    if day:
        return "day", ""
    return ("week", "not this week yet") if has_month else ("day", "any day")


def is_bigger(tag, thing, found):
    other = found.get(tag)
    return bool(other) and size_of(other["level"]) < size_of(thing["level"])


def under(tag, found):
    """What belongs to this directly, biggest first."""
    kids = [t for t in found.values() if tag in t["for"]]
    # If it's also for something that's under here, it's shown there and not twice
    kids = [k for k in kids if not any(is_above(tag, up, found) for up in k["for"])]
    return sorted(kids, key=lambda thing: size_of(thing["level"]))


def is_above(tag, other, found):
    """Is "other" somewhere under this one? It can't be under itself."""
    ups = found[other]["for"]
    return tag in ups or any(is_above(tag, up, found) for up in ups)


# --- How far you are ---


def count(*tags, found=None):
    """How much is done of everything under these goals, and how much there is.

    Only the smallest pieces count, and each of them once.
    """
    found = found or everything()
    pieces = {}
    for tag in tags:
        if tag in found:
            for piece, is_done in pieces_of(tag, found).items():
                pieces[piece] = pieces.get(piece, False) or is_done
    return sum(pieces.values()), len(pieces)


def pieces_of(tag, found):
    thing = found[tag]
    pieces = {}
    for kid in under(tag, found):
        if kid["level"] != "habit":  # a habit is never finished
            pieces |= pieces_of(kid["id"], found)
    if not pieces and (thing["done"] or thing["level"] in ("week", "day")):
        return {tag: bool(thing["done"])}
    if thing["done"]:  # you got there, so whatever was left doesn't matter
        return dict.fromkeys(pieces, True)
    return pieces


def habits_under(tag):
    """The habits that help this, or anything under it."""
    found = everything()
    mine = [thing for thing in found.values() if thing["level"] == "habit"]
    return [thing["name"] for thing in mine if is_above(tag, thing["id"], found)]


# --- The tree ---


def is_old(thing):
    """Finished before this week or this month, so it's not in the way."""
    done = thing["done"]
    if not done:
        return False
    if thing["level"] == "month":
        return done[:7] < months.this_month()
    if thing["level"] == "day" and not thing["for"]:
        return done < habits.today()  # on its own, a finished task goes the next day
    return done < week.monday()


def tree(only=None, folded=()):
    """Every line of the tree: how deep it is, the thing, and how many are under it.

    With "only", it's one goal and what's under it.
    """
    found = everything()
    lines = []

    def grow(thing, depth):
        kids = [kid for kid in under(thing["id"], found) if not is_old(kid)]
        lines.append({**thing, "depth": depth, "kids": len(kids)})
        if thing["id"] not in folded:
            for kid in kids:
                grow(kid, depth + 1)

    if only in found:
        grow(found[only], 0)
        return lines
    for thing in found.values():
        if thing["level"] == "life":
            grow(thing, 0)
    for level in LEVELS[1:]:  # and whatever isn't for anything bigger
        for thing in found.values():
            is_loose = thing["level"] == level and not thing["for"]
            if is_loose and not is_old(thing):
                grow(thing, 0)
    return lines


# --- What is it for? ---


def for_what(tag):
    """The bigger goals that this is for."""
    found = everything()
    return [found[up] for up in found[tag]["for"]] if tag in found else []


def for_what_habit(name):
    return for_what(HABIT + name)


def choices(level, but=None):
    """Everything bigger that it could be for, nearest first. Finished ones are out."""
    chosen = [goal["id"] for goal in for_what(but)]
    now = [goal["id"] for goal in goals.on_the_map()]
    found = []
    for thing in everything().values():
        is_here = thing["level"] != "month" or thing["id"] in now or thing["about"]
        is_open = is_here and not thing["done"] and thing["id"] != but
        if size_of(thing["level"]) < size_of(level) and (
            is_open or thing["id"] in chosen
        ):
            found.append(thing)
    return sorted(found, key=lambda thing: -size_of(thing["level"]))


def link(tag, ups):
    """Say what something is for. It knows by itself where that is kept."""
    found = everything()
    if tag.startswith(HABIT):
        goals.set_habit_homes(tag.removeprefix(HABIT), ups)
        return
    level = found[tag]["level"]
    if level == "year":
        goals.set_lives(tag, ups)
    elif level == "month":
        goals.set_bigs(tag, ups)
    elif level != "life":
        in_months = [up for up in ups if found[up]["level"] == "month"]
        goals.set_homes(tag, in_months)
        goals.set_helps(tag, [up for up in ups if up not in in_months])


# --- Adding ---


def add(level, name, up=None):
    """A new goal of this size, for the one above it. None if there's no room."""
    if level == "life":
        return goals.add_life(name)
    if level == "year":
        tag = goals.add_big(name)
    elif level == "month":
        tag = goals.add_goal(name)
    elif level == "week":
        tag = week.add(name)
    else:
        tag = goals.add_loose(name)
        goals.set_day(tag, habits.today())
    if tag and up:
        link(tag, [up])
    return tag
