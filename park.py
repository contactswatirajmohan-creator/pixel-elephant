"""The rules for the park: one new fact a day from each friend, and what was said."""

import random

import diary
import habits
import safe_file
from fact_cards import CARDS
from park_friends import FRIENDS

FILE = diary.FOLDER / "park.json"


def read():
    """What each friend has told you. It leaves out anything that makes no sense."""
    notes = safe_file.read(FILE)
    facts, chats = notes.get("facts"), notes.get("chats")
    facts = facts if isinstance(facts, dict) else {}
    chats = chats if isinstance(chats, dict) else {}
    return {
        "facts": {who: good_facts(who, facts) for who in FRIENDS},
        "chats": {who: good_chats(who, chats) for who in FRIENDS},
        "saved": [n for n in safe_file.list_in(notes, "saved") if who_knows(n)],
    }


def good_facts(who, facts):
    return [
        told
        for told in safe_file.list_in(facts, who)
        if isinstance(told, dict)
        and isinstance(told.get("day"), str)
        and find_fact(who, told.get("look up"))
    ]


def good_chats(who, chats):
    count = len(FRIENDS[who]["chats"])
    heard = safe_file.list_in(chats, who)
    return [n for n in heard if type(n) is int and 0 <= n < count]


def find_fact(who, name):
    found = [fact for fact in FRIENDS[who]["facts"] if fact["look up"] == name]
    return found[0] if found else None


def who_knows(name):
    """The friend who tells this fact, or None."""
    found = [who for who in FRIENDS if find_fact(who, name)]
    return found[0] if found else None


def told_by(who):
    """Every fact this friend has told you, oldest first. Each one only once."""
    names = [told["look up"] for told in read()["facts"][who]]
    return [find_fact(who, name) for name in dict.fromkeys(names)]


def fact_today(who):
    """What this friend told you today, or None if you haven't asked yet."""
    today = [t for t in read()["facts"][who] if t["day"] == habits.today()]
    return find_fact(who, today[-1]["look up"]) if today else None


def tell_fact(who):
    """A fact you haven't had from this friend. When they run out, the oldest one."""
    if fact_today(who):
        return fact_today(who)
    notes = read()
    names = [told["look up"] for told in notes["facts"][who]]
    facts = FRIENDS[who]["facts"]
    new = [fact for fact in facts if fact["look up"] not in names]
    if new:
        fact = random.choice(new)
    else:  # the one it's been longest since
        last = {name: place for place, name in enumerate(names)}
        fact = min(facts, key=lambda fact: last[fact["look up"]])
    note = {"day": habits.today(), "look up": fact["look up"], "guess": None}
    notes["facts"][who].append(note)
    safe_file.write(FILE, notes)
    return fact


# --- Guess first ---


def note_today(notes, who):
    today = [told for told in notes["facts"][who] if told["day"] == habits.today()]
    return today[-1] if today else None


def is_waiting(who):
    """Has this friend asked you something that you haven't answered?"""
    note = note_today(read(), who)
    return bool(note) and "guess" in note and note["guess"] is None


def guess(who, answer):
    """Your guess. There's no wrong price for it, only a right answer."""
    notes = read()
    note_today(notes, who)["guess"] = answer
    safe_file.write(FILE, notes)


def was_right(who):
    """True or False, or None if you never had to guess."""
    note = note_today(read(), who)
    given = note.get("guess") if note else None
    return None if given is None else given == answers(note["look up"])[0]


def answers(name):
    """The right one comes first here."""
    return CARDS[name][1]


def mixed_answers(name):
    """Always the same order for the same question, but not always right one first."""
    first, second = answers(name)
    return (first, second) if len(name) % 2 else (second, first)


# --- The treasure chest: facts that you want to keep ---


def saved():
    """The names of the facts in the chest, newest first."""
    return read()["saved"][::-1]


def keep(name):
    """Put it in the chest, or take it out if it's in there already."""
    notes = read()
    if name in notes["saved"]:
        notes["saved"].remove(name)
    else:
        notes["saved"].append(name)
    safe_file.write(FILE, notes)
    return name in notes["saved"]


def chat(who):
    """Something to talk about that you haven't heard, until there's nothing left."""
    notes = read()
    heard = notes["chats"][who]
    chats = FRIENDS[who]["chats"]
    new = [n for n in range(len(chats)) if n not in heard]
    if not new:
        new = [n for n in range(len(chats)) if n != heard[-1]]
        heard = []
    number = random.choice(new)
    notes["chats"][who] = [*heard, number]
    safe_file.write(FILE, notes)
    return chats[number]


def talked_today():
    return [who for who in FRIENDS if fact_today(who) and not is_waiting(who)]
