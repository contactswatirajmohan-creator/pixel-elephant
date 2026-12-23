"""The note on his wall: what you want from life, and what this year does about it.

There are no bars here. You don't finish these. They're something to look forward to.
"""

import goals
import months
from map_rows import Entry

LIFE_PAGES = ("life", "edit life")
EMPTY_NOTE = (
    "This is a note on my wall. It's for what you want from life. A garden. A book "
    "with your name on it. To be somebody who swims.\n\n"
    "They don't need a plan. They don't get a bar. I only want to see them when I "
    "wake up.\n\n"
    "Write the first one on the left. You can cross it out. I've got more notes."
)
NOTHING_YET = (
    "There's nothing about it in your goals for {year}. That's allowed. It's on the "
    "wall so that we can look forward to it.\n\n"
    "If you do want to start, add a goal for the year, and say that it's for this."
)
SOMETHING = (
    "This is the part you're doing in {year}:\n\n{goals}\n\nI look at it from my bed."
)


class LifePages:
    """MapWindow is built on top of this, so "self" is the window."""

    def life_goal(self):
        """The one you're looking at, or else the first one."""
        life = goals.life_goals()
        found = [goal for goal in life if goal["id"] == self.life_open]
        return (found or life or [None])[0]

    def show_life(self):
        life = goals.life_goals()
        self.add_words("What you want from life. No hurry, and no bars.")
        now = self.life_goal()
        rows = []
        for goal in life:
            count = len(goals.years_for(goal["id"]))
            side = f"{count} this year" if count else ""
            row = Entry(goal["name"], side, goal is now or goal == now)
            row.picked.connect(lambda tag=goal["id"]: self.read_note(tag))
            rows.append(row)
        self.add_scroll(rows, 170)
        if len(life) < goals.MOST_LIFE:
            self.add_field("Something you'd love, one day", self.add_life)
        if now:
            self.add_buttons(
                ("Edit", lambda: self.look_at("edit life")),
                ("Move to the year", self.move_to_year),
                ("Put away", lambda: self.put_away(self.life_goal()["id"], "life")),
            )

    def show_edit_life(self):
        goal = self.life_goal()
        self.add_words("Change any words you like. It saves as you type.")
        self.add_edit(goal["id"], goal["name"])
        self.add_buttons(("Done", lambda: self.look_at("life")), yellow=True)

    def read_note(self, tag=None):
        self.life_open = tag or self.life_open
        goal = self.life_goal()
        if goal is None:
            page = {"title": "An empty note", "text": EMPTY_NOTE}
        else:
            self.life_open = goal["id"]
            page = {"title": goal["name"], "text": words_about(goal)}
        self.show_page({"kind": "life goal", **page}, slowly=False)

    def add_life(self, name):
        tag = goals.add_life(name)
        if tag:
            self.tell_the_others()
            self.read_note(tag)
            self.say("new life goal")
        return tag

    def move_to_year(self):
        """It turns out that you want to do it now."""
        tag = self.life_goal()["id"]
        if not goals.move_to_year(tag):
            self.say("big is full")
            return
        self.tell_the_others()
        self.open_big(tag)
        self.say("moved to the year")

    def move_to_life(self):
        """It's bigger than a year, so it goes on his wall."""
        tag = self.chosen_big
        if not goals.move_to_life(tag):
            self.say("note is full")
            return
        self.tell_the_others()
        self.life_open = tag
        self.look_at("life")
        self.say("moved to the note")


def words_about(goal):
    year = months.goal_year()
    now = goals.years_for(goal["id"])
    if not now:
        return NOTHING_YET.format(year=year)
    return SOMETHING.format(year=year, goals="\n".join(g["name"] for g in now))
