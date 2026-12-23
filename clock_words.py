"""Finds the time in a task's own words, such as "call the bank 3pm"."""

import re

import diary

STILL_WORTH_SAYING = 20  # minutes; after this he lets it go

# At the very end of the words: "15:30", "3pm", "3.30 pm" or "at 3"
TIME = re.compile(
    r"(?:^|\s)(?P<at>at\s+)?(?P<hour>\d{1,2})(?:[:.](?P<minute>\d\d))?"
    r"\s*(?P<half>[ap]\.?m\.?)?$",
    re.IGNORECASE,
)


def time_in(words):
    """The time as "15:00", or None. "Read 20" isn't a time, but "at 3" is."""
    found = TIME.search(words.strip())
    if not found:
        return None
    hour, minute = int(found["hour"]), int(found["minute"] or 0)
    half = (found["half"] or "").lower()
    if not half and not found["minute"] and not found["at"]:
        return None
    if half:
        if not 1 <= hour <= 12:
            return None
        hour = hour % 12 + (12 if half.startswith("p") else 0)
    elif 1 <= hour <= 7 and not found["hour"].startswith("0"):
        hour += 12  # "at 3" is after lunch. For the early one, write 3am or 03:00
    if hour > 23 or minute > 59:
        return None
    return f"{hour:02}:{minute:02}"


def in_order(steps):
    """The ones with a time come first, earliest at the top. The rest stay put."""
    return sorted(steps, key=lambda step: time_in(step["name"]) or "later")


def is_time_for(words):
    """Has its time just come? True for a few minutes, so that he can't miss it."""
    at = time_in(words)
    if at is None:
        return False
    now = diary.now()
    late = now.hour * 60 + now.minute - int(at[:2]) * 60 - int(at[3:])
    return 0 <= late <= STILL_WORTH_SAYING
