"""The Progress page: everything you're doing, on one page. It opens first."""

import about_you
import chain
import goals
import habits
import look_back
import months
import week
import world
from map_rows import Progress

TALL = 42  # how tall each line is, so that all seven fit without scrolling


class ProgressPages:
    """MapWindow is built on top of this, so "self" is the window."""

    def show_progress(self):
        """From today to the big things. Click a line to open its page."""
        for words, (done, total), about, action in self.all_progress():
            row = Progress(words, done, total, about if not total else "")
            row.setFixedHeight(TALL)
            row.picked.connect(action)
            self.rows.addWidget(row)

    def all_progress(self):
        """For each line: its name, how far you are, and what to say if it's empty."""
        month = months.this_month()
        days = look_back.days_between(f"{month}-01", look_back.last_day(month))
        years = [goal["id"] for goal in goals.big_goals()]
        name = months.name(month)
        left = world.to_next()
        lanterns = ("Lanterns: every place is open", left or (1, 1))
        if left:
            more = left[1] - left[0]
            lanterns = (f"Lanterns: {more} more open a new place", left)
        fine = "none, and that's fine"
        return [
            ("Today's tasks", count_done(goals.for_today()), fine, self.open_today),
            ("Today's habits", self.ticked_habits(), "none yet", self.open_today),
            (
                "This week's goals",
                count_done(week.plan()),
                "pick a few >",
                self.opens("week"),
            ),
            (
                f"{name}'s goals",
                chain.count(*(goal["id"] for goal in self.goals)),
                "no steps yet" if self.goals else "none yet",
                self.opens("goals"),
            ),
            (
                f"{name}'s habits",
                look_back.add_up(days),
                "none yet",
                lambda: self.look_at_month(month),
            ),
            (
                f"Goals for {months.goal_year()}",
                chain.count(*years),
                "in pieces >",
                self.opens("big"),
            ),
            (*lanterns, "", self.opens("world")),
        ]

    def opens(self, view):
        return lambda: self.look_at(view)

    def ticked_habits(self):
        mine = about_you.read().get("habits") or []
        ticked = habits.done_on(habits.today())
        return sum(1 for habit in mine if habit in ticked), len(mine)


def count_done(steps):
    return sum(1 for step in steps if step.get("done")), len(steps)
