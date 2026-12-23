"""The rules for "Sit with me". How it looks is in habit_list.py."""

import math
from datetime import timedelta

import diary

LENGTHS = {10: "ten", 25: "twenty-five", 45: "forty-five"}  # minutes, and in words


class Sitting:
    """One stretch of work, with the elephant beside you."""

    def __init__(self, task, minutes):
        self.task = task
        self.length = f"{LENGTHS[minutes]} minutes"
        self.started = diary.now()
        self.ends = self.started + timedelta(minutes=minutes)

    def minutes_left(self):
        seconds = (self.ends - diary.now()).total_seconds()
        return max(0, math.ceil(seconds / 60))

    def minutes_done(self):
        """How long you've really sat, and never more than you asked for."""
        end = min(diary.now(), self.ends)
        return max(0, int((end - self.started).total_seconds() // 60))

    def is_over(self):
        return diary.now() >= self.ends
