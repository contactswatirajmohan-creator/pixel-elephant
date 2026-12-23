"""The rules for adventures: when he has earned one, and when he's back."""

import diary
import habits
import safe_file
import week
from souvenirs import SOUVENIRS

FILE = diary.FOLDER / "adventures.json"
GOOD_DAYS = 4  # a week with habits ticked on this many days is a really good one
TRIP = 60  # minutes
FIRST_TRIP = 5  # his very first one is short, so that you see how it works
FIRST = "the first one"
MOST_NAMED = 3  # how many finished things to name on a souvenir


def read():
    """Every trip he has earned, oldest first."""
    found = safe_file.list_in(safe_file.read(FILE), "trips")
    return [t for t in found if isinstance(t, dict) and isinstance(t.get("why"), str)]


def write(trips):
    safe_file.write(FILE, {"trips": trips})


def notice():
    """Has this week become a really good one? Then he has earned a trip."""
    trips = read()
    if len(trips) >= len(SOUVENIRS):
        return  # he has been everywhere there is, so far
    earned = [trip.get("for") for trip in trips]
    if FIRST not in earned:
        why = "You gave me a map. It would have been rude not to use it."
        trips.append({"for": FIRST, "why": why, "minutes": FIRST_TRIP})
        write(trips)
    elif week.monday() not in earned:
        why = what_was_good()
        if why:
            trips.append({"for": week.monday(), "why": why, "minutes": TRIP})
            write(trips)


def what_was_good():
    """What you did to earn it, or None if the week isn't there yet."""
    steps = week.plan()
    if steps and all(step.get("done") for step in steps):
        names = [step["name"] for step in steps[:MOST_NAMED]]
        more = len(steps) - len(names)
        words = ", ".join(names) + (f", and {more} more" if more else "")
        return f"You did everything you planned: {words}."
    days = [d for d in habits.last_seven_days() if d["day"] >= week.monday()]
    good = sum(1 for day in days if day["done"])
    if good >= GOOD_DAYS:
        return f"You looked after yourself on {good} days in one week."
    return None


def next_trip():
    """The first trip he has earned and not come home from, or None."""
    return next((trip for trip in read() if not trip.get("home")), None)


def is_ready_to_go():
    trip = next_trip()
    return trip is not None and not trip.get("left")


def is_away():
    trip = next_trip()
    return trip is not None and bool(trip.get("left"))


def minutes_left():
    trip = next_trip() or {}
    gone = diary.minutes_since(trip.get("left"))
    minutes = trip.get("minutes")
    if gone is None or not isinstance(minutes, int):
        return 0  # the note is damaged, so he just comes home
    return max(0, minutes - gone)


def leave():
    change("left", diary.now().isoformat())


def come_home():
    change("home", diary.now().isoformat())


def change(what, value):
    """Write something on the trip he is on."""
    trips = read()
    for trip in trips:
        if not trip.get("home"):
            trip[what] = value
            break
    write(trips)


def shelf():
    """Every souvenir he has brought home, with the trip it came from."""
    home = [trip for trip in read() if trip.get("home")]
    return list(zip(SOUVENIRS, home))


def has_something_new():
    return any(not trip.get("seen") for _, trip in shelf())


def mark_as_seen():
    trips = read()
    for trip in trips:
        if trip.get("home"):
            trip["seen"] = True
    write(trips)
