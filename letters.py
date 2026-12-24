"""The rules for letters: one from him every day, and yours to him.

What you write stays in one file on this computer. He never sends it anywhere,
and he only ever quotes your own words back to you.
"""

import random
from datetime import date

import diary
import habits
import his_letters as words
import news
import safe_file
import story

FILE = diary.FOLDER / "letters.json"
SUNDAY = 6  # Python counts the days of the week from Monday, which is 0
OLD_NEWS = 8  # days of headlines to keep, for his questions
CHOICES = 3
LATE_MORNING = 11  # o'clock
LONGEST_WIN = 80  # letters of a win that he repeats back to you
WINS = 3


def read():
    notes = safe_file.read(FILE)
    his = [item for item in safe_file.list_in(notes, "his") if is_his(item)]
    yours = [item for item in safe_file.list_in(notes, "yours") if is_yours(item)]
    old = notes.get("headlines")
    return {
        "his": his,
        "yours": yours,
        "headlines": old if isinstance(old, dict) else {},
    }


def is_day(text):
    try:
        return bool(date.fromisoformat(text))
    except (TypeError, ValueError):
        return False


def is_his(item):
    return (
        isinstance(item, dict)
        and is_day(item.get("day"))
        and isinstance(item.get("title"), str)
        and isinstance(item.get("text"), str)
    )


def is_yours(item):
    return (
        isinstance(item, dict)
        and is_day(item.get("day"))
        and isinstance(item.get("text"), str)
        and all(isinstance(win, str) for win in safe_file.list_in(item, "wins"))
    )


# --- From him ---


def arrive():
    """Today's letter, if it isn't here yet. The news may join it a bit later."""
    notes = read()
    today = habits.today()
    letter = next((item for item in notes["his"] if item["day"] == today), None)
    stories = news.todays()
    if letter and (letter.get("news") or not stories):
        return
    if letter is None:
        letter = write_one(notes, today)
        notes["his"].append(letter)
    if stories:
        letter["news"] = stories[0]
        letter["question"] = make_question(stories, notes["headlines"], today)
        notes["headlines"][today] = [item["headline"] for item in stories]
        for day in sorted(notes["headlines"])[:-OLD_NEWS]:
            del notes["headlines"][day]
    safe_file.write(FILE, notes)


def write_one(notes, today):
    """Pick the next letter. The first one says hello, and Sundays are the story."""
    sent = [item["title"] for item in notes["his"]]
    fresh = [item for item in words.LETTERS if item["title"] not in sent]
    if not sent:
        letter = words.FIRST
    elif date.fromisoformat(today).weekday() == SUNDAY and story.pages():
        letter = {"title": "The story so far", "text": so_far()}
    elif fresh:
        letter = fresh[0]
    else:
        letter = words.SHORT[len(sent) % len(words.SHORT)]
    parts = ["Dear you,", about_you(notes), letter["text"]]
    if letter.get("look up"):
        parts.append(f"(That happened. Look up: {letter['look up']}.)")
    text = "\n\n".join(part for part in parts if part)
    return {"day": today, "title": letter["title"], "text": text, "seen": False}


def so_far():
    """The story again, as far as you've read it."""
    found = story.pages()
    scenes = sum(1 for page in found if page["kind"] == "scene")
    parts = [text for needed, text in words.SO_FAR if scenes >= needed]
    left = len(story.PAGES) - len(found)
    end = words.SO_FAR_END.format(left=left) if left else words.SO_FAR_DONE
    return "\n\n".join([words.SO_FAR_START, *parts, end])


def about_you(notes):
    """A word about your last letter and your last answer, if they're new."""
    if not notes["his"]:
        return ""
    last = notes["his"][-1]
    parts = []
    yours = [item for item in written(notes) if item["day"] >= last["day"]]
    if yours:
        wins = [win for win in yours[-1]["wins"] if win.strip()]
        if wins:
            win = shorten(random.choice(wins).strip())
            parts.append(random.choice(words.ABOUT_A_WIN).format(win=win))
        else:
            parts.append(random.choice(words.ABOUT_A_LETTER))
    question = last.get("question")
    if question and question.get("picked") is not None:
        is_right = question["picked"] == question["right"]
        parts.append(random.choice(words.WAS_RIGHT if is_right else words.WAS_WRONG))
    return " ".join(parts)


def shorten(text):
    if len(text) <= LONGEST_WIN:
        return text.rstrip(".")
    return text[:LONGEST_WIN].rsplit(" ", 1)[0] + "..."


def make_question(stories, headlines, today):
    """Three real headlines. He never makes one up."""
    right = random.choice(stories[1:] or stories)
    todays = [item["headline"] for item in stories]
    old = [h for day, hs in headlines.items() if day != today for h in hs]
    old = [headline for headline in dict.fromkeys(old) if headline not in todays]
    if len(old) >= CHOICES - 1:
        kind = "new"
        others = random.sample(old, CHOICES - 1)
    else:  # he hasn't any old news yet
        kind = "fits"
        others = [h for h in todays[1:] if h != right["headline"]][: CHOICES - 1]
        if len(others) < CHOICES - 1 or not right["summary"]:
            return None
    choices = [right["headline"], *others]
    random.shuffle(choices)
    return {
        "kind": kind,
        "choices": choices,
        "right": choices.index(right["headline"]),
        "summary": right["summary"],
        "link": right["link"],
        "picked": None,
    }


def news_part(letter):
    """The second half of his letter, about the real world."""
    top = letter.get("news")
    if not top:
        return words.NO_NEWS
    parts = [words.NEWS_TOP, top["headline"], top["summary"]]
    question = letter.get("question")
    if question:
        ask = words.ASK_NEW if question["kind"] == "new" else words.ASK_FITS
        parts.append(ask)
    return "\n\n".join(part for part in parts if part)


def answer(day, choice):
    """Your answer to his question. Only the first one counts."""
    notes = read()
    for letter in notes["his"]:
        question = letter.get("question")
        if letter["day"] == day and question and question["picked"] is None:
            question["picked"] = choice
            safe_file.write(FILE, notes)
            return choice == question["right"]
    return False


def has_new():
    return any(not letter.get("seen") for letter in read()["his"])


def mark_as_seen(day):
    notes = read()
    for letter in notes["his"]:
        if letter["day"] == day and not letter.get("seen"):
            letter["seen"] = True
            safe_file.write(FILE, notes)


def mark_as_unread(day):
    """You'd like to read it again later. It goes back to how it arrived."""
    notes = read()
    for letter in notes["his"]:
        if letter["day"] == day:
            letter["seen"] = False
    safe_file.write(FILE, notes)


def count_new():
    return sum(1 for letter in read()["his"] if not letter.get("seen"))


def should_tell():
    """He mentions today's letter once. After that, it waits for you.

    He gives the news until late morning to arrive, because it goes in the letter.
    """
    his = read()["his"]
    if not his or his[-1].get("seen") or his[-1].get("announced"):
        return False
    return bool(his[-1].get("news")) or diary.now().hour >= LATE_MORNING


def mark_as_told():
    notes = read()
    notes["his"][-1]["announced"] = True
    safe_file.write(FILE, notes)


# --- From you ---


def written(notes):
    """The letters of yours that have something in them, oldest first."""
    full = [i for i in notes["yours"] if i["text"].strip() or any(i["wins"])]
    return sorted(full, key=lambda item: item["day"])


def yours_on(day):
    found = [item for item in read()["yours"] if item["day"] == day]
    return found[0] if found else {"day": day, "wins": [""] * WINS, "text": ""}


def save_yours(day, wins, text):
    notes = read()
    notes["yours"] = [item for item in notes["yours"] if item["day"] != day]
    notes["yours"].append({"day": day, "wins": wins, "text": text})
    safe_file.write(FILE, notes)


def as_text(yours):
    """Your letter, the way it looks on the page."""
    wins = [win.strip() for win in yours["wins"] if win.strip()]
    lines = "\n".join(f"{place}. {win}" for place, win in enumerate(wins, start=1))
    return "\n\n".join(part for part in (lines, yours["text"].strip()) if part)


def timeline():
    """His letters and yours together, newest first."""
    notes = read()
    both = [("his", item["day"], item) for item in notes["his"]]
    both += [("yours", item["day"], item) for item in written(notes)]
    both.sort(key=lambda item: (item[1], item[0] == "yours"))
    return both[::-1]
