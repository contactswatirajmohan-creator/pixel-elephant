"""The rules for coins: how you earn them, what you bought, and his gifts to you.

Habits pay for how much of your day you did, not for how many you have. Nothing ever
takes coins away. If you untick something and tick it again, it only pays once.
about.py shows these rules in his words, with the numbers from here.
"""

import uuid
from datetime import date, timedelta

import diary
import goals
import habits
import look_back
import pixels
import safe_file
import week
import world
from shop_things import GIFTS, POUCH, POUCH_HOLDS, THINGS, part_of

FILE = diary.FOLDER / "coins.json"

# For habits: how much of them you did that day, and the coins you have by then
HABITS = [(0.5, 1), (0.75, 2), (1, 3)]
TASK = 1  # something small, for one day
TASKS_A_DAY = 5  # only this many pay, so a longer list isn't worth more
STEP = 2  # part of a goal for the month
WEEK_GOAL = 5  # one of the goals you picked for the week
WEEK = 10  # extra, for finishing all of them
GOAL = 25  # a whole goal for the month
BRAVE_THING = 3
TALK = 1  # a friend in the park has told you something, once a day for each
TALKS_A_DAY = 5  # only this many pay, however many friends he makes
WELCOME = 10  # so that your purse is never empty the first time

GIFT_DAY = 6  # Sunday, because Monday is 0
GIFT_HOUR = 16
FIRST = "the first one"
GIFT_COINS = "gift coins"


def read():
    notes = safe_file.read(FILE)
    earned = notes.get("earned")
    wearing = notes.get("wearing")
    return {
        "earned": {
            tag: coins
            for tag, coins in (earned if isinstance(earned, dict) else {}).items()
            if type(coins) is int and coins > 0
        },
        "things": [
            thing
            for thing in safe_file.list_in(notes, "things")
            if isinstance(thing, dict)
            and isinstance(thing.get("day"), str)
            and str(thing.get("thing")) in THINGS
        ],
        "wearing": {
            part: name
            for part, name in (wearing if isinstance(wearing, dict) else {}).items()
            if isinstance(name, str) and part in THINGS.get(name, {})
        },
        "gifts": [
            gift
            for gift in safe_file.list_in(notes, "gifts")
            if isinstance(gift, dict) and isinstance(gift.get("opened", ""), str)
        ],
    }


def write(notes):
    safe_file.write(FILE, notes)


# --- Earning ---


def begin():
    """The first time, pay for everything you've already done. True if it just did."""
    if safe_file.read(FILE):
        return False
    notes = read()
    earned = notes["earned"]
    earned["welcome"] = WELCOME
    for goal in goals.read():
        if goal.get("done"):
            earned[f"goal {goal['id']}"] = GOAL
        for step in goal["steps"]:
            if step.get("done"):
                earned[f"step {step['id']}"] = STEP
    for day, _ in habits.every_day():
        earned.update(for_habits(day))
    write(notes)
    return True


def pay(tag, coins):
    """Put coins in your purse. Each thing you finish pays only once."""
    begin()
    notes = read()
    if tag not in notes["earned"]:
        notes["earned"][tag] = coins
        write(notes)


def for_habits(day):
    """What that day's habits have earned: a bit more at half, at most, and at all."""
    part = look_back.days_between(day, day)[0]["part"] or 0
    found, before = {}, 0
    for needed, coins in HABITS:
        if part >= needed:
            found[f"habits {day} {coins}"] = coins - before
        before = coins
    return found


def pay_for_habits(day):
    if any(tag.startswith(f"habit {day} ") for tag in read()["earned"]):
        return  # that day was paid by the old rule, one coin each
    for tag, coins in for_habits(day).items():
        pay(tag, coins)


def pay_for_talk(friend):
    today = f"park {habits.today()}"
    if sum(paid.startswith(today) for paid in read()["earned"]) < TALKS_A_DAY:
        pay(f"{today} {friend}", TALK)


def pay_for_step(tag, was_for_week):
    """A goal for the week pays more than a step, and a step more than a task."""
    begin()
    earned = read()["earned"]
    if any(paid.endswith(f" {tag}") for paid in earned):
        return
    if was_for_week:
        pay(f"step {tag}", WEEK_GOAL)
    elif not goals.is_loose(tag):
        pay(f"step {tag}", STEP)
    else:
        today = f"task {habits.today()}"
        if sum(paid.startswith(today) for paid in earned) < TASKS_A_DAY:
            pay(f"{today} {tag}", TASK)


def finish_step(tag):
    """Tick a step, or undo it, and get paid. Returns what happened, like week.py.

    There's one more thing that can happen here: "day done", when that was the last
    one on today's list.
    """
    moment, found = week.finish_step(tag)
    if moment != "undone":
        pay_for_step(tag, week.is_goal(tag))
        if world.after_task(tag):
            moment = "day done" if moment == "step done" else moment
    if moment == "week done":
        pay(f"week {week.monday()}", WEEK)
    return moment, found


def have():
    notes = read()
    spent = sum(price_paid(thing) for thing in notes["things"])
    return max(0, sum(notes["earned"].values()) - spent)


def price_paid(thing):
    price = thing.get("price")
    return price if type(price) is int else 0


# --- Buying ---


def buy(name):
    """Buy something for him. Returns its name tag, or None if you can't."""
    thing = THINGS[name]
    if have() < thing["price"] or (owns(name) and thing["shop"] != "treats"):
        return None
    notes = read()
    tag = uuid.uuid4().hex[:8]
    new = {"id": tag, "thing": name, "day": habits.today(), "price": thing["price"]}
    notes["things"].append(new)
    write(notes)
    if part_of(name):
        wear(name)
    return tag


def owns(name):
    return any(thing["thing"] == name for thing in read()["things"])


def write_note(tag, words):
    """Why you gave it to him. He keeps every one of them."""
    notes = read()
    for thing in notes["things"]:
        if thing.get("id") == tag:
            thing["note"] = words
    write(notes)


def given():
    """Everything you've given him that he still has, newest first."""
    things = read()["things"][::-1]
    return [t for t in things if THINGS[t["thing"]]["shop"] != "treats"]


def plants():
    """The plants by his door, in the order you bought them."""
    names = [thing["thing"] for thing in read()["things"]]
    return [name for name in names if THINGS[name]["shop"] == "plants"]


def treat_of_the_day():
    """The last thing you fed him today, or None."""
    for thing in read()["things"][::-1]:
        is_treat = THINGS[thing["thing"]]["shop"] == "treats"
        if is_treat and thing.get("day") == habits.today():
            return thing["thing"]
    return None


# --- Clothes ---


def is_wearing(name):
    return name in read()["wearing"].values()


def wear(name):
    """Put it on, or take it off if it's on already."""
    notes = read()
    part = part_of(name)
    if notes["wearing"].get(part) == name:
        del notes["wearing"][part]
    else:
        notes["wearing"][part] = name
    write(notes)
    get_dressed()


def get_dressed():
    """Every picture of him looks here to see what he has on."""
    pixels.WEARING.clear()
    for part, name in read()["wearing"].items():
        pixels.WEARING[part] = THINGS[name][part]


# --- His gifts to you ---


def this_weeks_gift():
    """The Monday of the last week that had its gift hour, such as "2026-12-21"."""
    today = date.fromisoformat(habits.today())
    is_time = today.weekday() == GIFT_DAY and (
        diary.now().hour >= GIFT_HOUR or diary.now().date() > today
    )
    monday = date.fromisoformat(week.monday())
    return (monday if is_time else monday - timedelta(days=7)).isoformat()


def wrap_gift():
    """Once a week he has something for you. If you were away, it waits."""
    begin()
    notes = read()
    gifts = notes["gifts"]
    weeks = [str(gift.get("for") or "") for gift in gifts]
    if any(not gift.get("opened") for gift in gifts):
        return  # one at a time
    if FIRST not in weeks:
        # This one is for now. The next one comes on the next Sunday.
        gifts.append({"for": FIRST, "after": this_weeks_gift()})
    elif max([str(gifts[0].get("after") or ""), *weeks[1:]]) < this_weeks_gift():
        gifts.append({"for": this_weeks_gift()})
    else:
        return
    write(notes)


def gifts():
    """Every gift he's given you, oldest first: what it is, and when you got it."""
    return [
        (GIFTS[number] if number < len(GIFTS) else POUCH, gift)
        for number, gift in enumerate(read()["gifts"])
    ]


def has_gift():
    return any(not gift.get("opened") for _, gift in gifts())


def should_tell():
    return any(not g.get("opened") and not g.get("told") for _, g in gifts())


def mark_as_told():
    change_last_gift("told", True)


def open_gift():
    if not has_gift():
        return
    what, gift = gifts()[-1]
    change_last_gift("opened", habits.today())
    if what is POUCH:
        pay(f"{GIFT_COINS} {gift['for']}", POUCH_HOLDS)


def change_last_gift(what, value):
    notes = read()
    notes["gifts"][-1][what] = value
    write(notes)
