"""Your life goals, which are the notes on his wall. They're the top of the tree."""

import chain
import goals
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
    "There's nothing under it yet. That's allowed. It's on the wall so that we can "
    "look forward to it.\n\n"
    "When you want to start, click \"Break down\". First comes a goal for the year, "
    "then one for the month, then the week, then today."
)
MOST_LINES = 14  # how many fit on the page
LONGEST = 60  # letters in one line


class LifePages:
    """MapWindow is built on top of this, so "self" is the window."""

    def life_goal(self):
        """The one you're looking at, or else the first one."""
        life = goals.life_goals()
        found = [goal for goal in life if goal["id"] == self.life_open]
        return (found or life or [None])[0]

    def show_life(self):
        life = goals.life_goals()
        self.add_words("Your life goals. They're also the notes on his wall.")
        now = self.life_goal()
        rows = []
        for goal in life:
            done, total = chain.count(goal["id"])
            side = f"{done} of {total}" if total else ""
            row = Entry(goal["name"], side, goal is now or goal == now)
            row.picked.connect(lambda tag=goal["id"]: self.read_note(tag))
            rows.append(row)
        self.add_scroll(rows, 170)
        if len(life) < goals.MOST_LIFE:
            self.add_field("Something you'd love, one day", self.add_life)
        if now:
            self.add_buttons(
                ("Break down >", lambda: self.open_tree(self.life_goal()["id"])),
                ("Edit", lambda: self.look_at("edit life")),
                ("To the year", self.move_to_year),
                ("Put away", lambda: self.put_away(self.life_goal()["id"], "life")),
                yellow=True,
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
    """Everything under it, from big to small. Each size starts further in."""
    lines = [line for line in chain.tree(goal["id"]) if line["depth"]]
    if not lines:
        return NOTHING_YET
    words = []
    for line in lines[:MOST_LINES]:
        start = f"{'  ' * (line['depth'] - 1)}{line['level'].upper()}  "
        mark = " (done)" if line["done"] else ""
        words.append(start + shorten(line["name"], LONGEST - len(start + mark)) + mark)
    if len(lines) > MOST_LINES:
        words.append(f"And {len(lines) - MOST_LINES} more.")
    return "This is what helps it:\n\n" + "\n".join(words)


def shorten(name, room):
    return name if len(name) <= room else name[: room - 3].rstrip() + "..."
