"""The goal pages of the map: big goals, this month, one goal, and putting away.

map_window.py is the window. These are the pages it can show on the left.
"""

from datetime import date

from PySide6.QtWidgets import QLineEdit, QPushButton

import breakdown
import chain
import diary
import goals
import habits
import months
from map_rows import LEFT, SMALL, Entry, Progress, Step, elided


def this_month():
    return date.fromisoformat(habits.today()).strftime("%B")


def next_month():
    month = int(habits.today()[5:7]) % 12 + 1
    return date(2000, month, 1).strftime("%B")


# What goes in front of a name in the drawer, so you know what it was
KEPT_FROM = {"step": "Step: ", "habit": "Habit: ", "big": "Year: ", "life": "Life: "}


class GoalPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- Goals for the year ---

    def show_big_goals(self):
        big = goals.big_goals()
        year = months.goal_year()
        words = f"What would make {year} a good year?"
        if year > date.fromisoformat(habits.today()).year:
            words = f"It's December, so this is for {year}. What would make it good?"
        self.add_words(words)
        rows = []
        for goal in big:
            done, total = chain.count(goal["id"])
            about = self.for_words(goal) if total else "break it down >"
            row = Progress(goal["name"], done, total, about)
            row.picked.connect(lambda tag=goal["id"]: self.open_big(tag))
            rows.append(row)
        self.add_scroll(rows, 184 if big else 20)
        if len(big) < goals.MOST_BIG:
            self.add_field("Add a goal for the year", self.add_big)
        tree = ("See it all on one tree >", self.open_tree)
        self.add_buttons(tree, *self.away_button())

    def open_big(self, tag):
        self.look_at("one big", big=tag)

    def add_big(self, name):
        tag = goals.add_big(name)
        if tag:
            self.tell_the_others()
            self.open_big(tag)
            self.ask_if_useful(tag, then="one big")
            self.say("new big goal")
        return tag

    def show_one_big(self):
        goal = self.big_goal()
        self.add_buttons(("< The year", lambda: self.look_at("big")))
        self.add_title(goal["name"])
        now = [piece["id"] for piece in goals.on_the_map()]
        lives = elided(self, SMALL, self.for_words(goal), LEFT - 30)
        rows = [self.heading(lives)] if lives else []
        pieces = goals.pieces_of(goal["id"])
        for piece in pieces:
            is_now = piece["id"] in now
            about = "reached" if piece.get("done") else ""
            action = self.choose
            if piece.get("waiting"):
                about = f"in {months.name(piece['waiting'])}"
                action = self.open_waiting
            can_click = is_now or bool(piece.get("waiting"))
            row = Progress(piece["name"], *chain.count(piece["id"]), about, can_click)
            row.picked.connect(lambda tag=piece["id"], action=action: action(tag))
            rows.append(row)
        if not pieces:
            rows.append(self.heading("Nothing here yet. Let's cut off a piece."))
        helpers = chain.habits_under(goal["id"])
        if helpers:
            rows.append(self.heading("Habits that help"))
        for habit in helpers:
            row = Entry(habit, "habit >", is_chosen=False)
            row.picked.connect(self.open_today)
            rows.append(row)
        self.add_scroll(rows, 122)
        self.add_field(f"A piece of it for {this_month()}", self.add_piece)
        self.add_buttons(("Help me break it down >", self.break_down), yellow=True)
        self.add_buttons(
            ("Edit", lambda: self.look_at("edit big")),
            ("Ideas for luck >", lambda: self.look_at("ideas")),
            ("Put away", lambda: self.put_away(goal["id"], "big")),
        )

    def big_goal(self):
        big = goals.big_goals()
        return next((goal for goal in big if goal["id"] == self.chosen_big), None)

    def add_piece(self, name):
        return self.add_goal(name, big=self.chosen_big)

    # --- Help with breaking it down ---

    def break_down(self):
        self.look_at("break down")

    def show_break_down(self):
        goal = self.big_goal()
        kind = breakdown.kind_of(goal)
        self.add_title(goal["name"])
        self.add_buttons((f"Sounds like {breakdown.NAMES[kind]}. Change?", self.rekind))
        taken = [piece["name"] for piece in goals.pieces_of(goal["id"])]
        rows = [self.heading(f"Pieces that could fit in {this_month()}")]
        for name in breakdown.pieces(kind):
            row = Entry(name, "added" if name in taken else "+ add", name in taken)
            if name not in taken:
                row.picked.connect(lambda name=name: self.add_piece(name))
            rows.append(row)
        self.add_scroll(rows, 176)
        self.add_field("Or in your own words", self.add_piece)

    def rekind(self):
        goal = self.big_goal()
        kind = breakdown.next_kind(breakdown.kind_of(goal))
        goals.change_big(goal["id"], kind=kind)
        self.show_side()

    def show_step_ideas(self):
        goal = self.goal()
        big = [up["item"] for up in chain.for_what(goal["id"])] + [goal]
        self.add_title(goal["name"])
        taken = [step["name"] for step in goal["steps"]]
        rows = [self.heading("First steps, if you want them")]
        for name in breakdown.steps_for(goal["name"], breakdown.kind_of(big[0])):
            row = Entry(name, "added" if name in taken else "+ add", name in taken)
            if name not in taken:
                row.picked.connect(lambda name=name: self.add_step(name))
            rows.append(row)
        self.add_scroll(rows, 180)
        self.add_step_field(goal)
        self.add_buttons(("Done", lambda: self.look_at("goal")), yellow=True)

    # --- This month ---

    def show_all_goals(self):
        """Everything you're working towards this month. Click one to open it."""
        done, total = chain.count(*(goal["id"] for goal in self.goals))
        self.add_total(f"{this_month()}, all together", done, total)
        rows = []
        for goal in self.goals:
            about = "reached" if goal.get("done") else self.for_words(goal)
            row = Progress(goal["name"], *chain.count(goal["id"]), about)
            row.picked.connect(lambda tag=goal["id"]: self.choose(tag))
            rows.append(row)
        waiting = len(goals.waiting_for(months.this_month()))
        if waiting:
            row = Entry(f"{waiting} waiting for some room", "open >", is_chosen=False)
            row.picked.connect(self.open_waiting_room)
            rows.append(row)
        self.add_scroll(rows, 200)
        buttons = [("Calendar >", lambda: self.look_at("calendar"))]
        buttons += self.away_button()
        if len(self.goals) < goals.MOST_GOALS:
            buttons.insert(0, ("+ new goal", self.start_new_goal))
        self.add_buttons(*buttons)

    def show_new_goal(self):
        self.add_words(f"What do you want to get done before {next_month()}?")
        self.add_field("Such as: send five applications", self.add_goal_and_ask)
        big = goals.big_goals()
        if big:
            self.add_words("Or cut a piece off a goal for the year:")
            rows = []
            for goal in big:
                row = Entry(goal["name"], "pieces >", is_chosen=False)
                row.picked.connect(
                    lambda tag=goal["id"]: self.look_at("break down", big=tag)
                )
                rows.append(row)
            self.add_scroll(rows, 148)
        calendar = ("Calendar >", lambda: self.look_at("calendar"))
        if self.goals:
            this = ("< This month", lambda: self.look_at("goals"))
            self.add_buttons(this, calendar)
        else:
            self.add_buttons(calendar, *self.away_button())

    def add_goal_and_ask(self, name):
        """A goal for this month. Then he asks what it's for."""
        tag = self.add_goal(name)
        if tag:
            self.ask_if_useful(tag, then="goal")
        return tag

    def goal(self):
        return next(goal for goal in self.goals if goal["id"] == self.chosen)

    def show_way_round(self):
        """Back to the list, or on to the goal before or after this one."""
        buttons = [("< This month", lambda: self.look_at("goals"))]
        if len(self.goals) > 1:
            buttons.append(("< previous", lambda: self.go_along(-1)))
            buttons.append(("next >", lambda: self.go_along(1)))
        self.add_buttons(*buttons)

    def go_along(self, by):
        """The next goal along the road. After the last comes the first."""
        tags = [goal["id"] for goal in self.goals]
        self.choose(tags[(tags.index(self.chosen) + by) % len(tags)])

    def show_goal(self):
        goal = self.goal()
        self.show_way_round()
        helpers = len(chain.habits_under(goal["id"]))
        about = f"{helpers} habit{'s' * (helpers > 1)}" if helpers else ""
        about = ", ".join(words for words in (about, self.for_words(goal)) if words)
        bar = Progress(goal["name"], *chain.count(goal["id"]), about, can_click=False)
        self.rows.addWidget(bar)
        steps = goals.steps_of(goal)
        has_room = len(steps) <= goals.MOST_STEPS
        rows = []
        for step in steps:
            row = Step(step, LEFT if has_room else LEFT - 12)
            row.ticked.connect(self.tick_step)
            row.planned.connect(self.plan_step)
            row.removed.connect(self.take_off_step)
            rows.append(row)
        if has_room:
            for row in rows:
                self.rows.addWidget(row)
        else:  # it shares some with other goals
            self.add_scroll(rows, goals.MOST_STEPS * 29)
        self.add_step_field(goal)

        is_done = goal.get("done")
        words = "Not done after all" if is_done else "I did it!"
        buttons = [(words, lambda: self.tick_goal(goal["id"]))]
        if not is_done and len(goal["steps"]) < goals.MOST_STEPS:
            buttons.append(("Ideas", lambda: self.look_at("step ideas")))
        buttons.append(("Edit", lambda: self.look_at("edit goal")))
        buttons.append(("Put away", lambda: self.put_away(goal["id"], "goals")))
        self.add_buttons(*buttons)

    def take_off_step(self, tag):
        """If it's for another goal too, it only leaves this one."""
        if len(goals.homes_of(tag)) > 1:
            goals.unlink(tag, self.chosen)
            self.refresh()
            self.tell_the_others()
        else:
            self.put_away(tag)

    def add_step_field(self, goal):
        if goal.get("done") or len(goals.steps_of(goal)) >= goals.MOST_STEPS:
            return
        first = "What's the first small step?"
        self.add_field("Add the next step" if goal["steps"] else first, self.add_step)

    # --- Changing the words ---

    def show_edit_goal(self):
        goal = self.goal()
        self.add_words("Change any words you like. It saves as you type.")
        self.add_edit(goal["id"], goal["name"])
        for step in goal["steps"]:
            self.add_edit(step["id"], step["name"], is_step=True)
        buttons = [
            ("Done", lambda: self.look_at("goal")),
            ("What for?", lambda: self.ask_what_for(goal["id"], "goal")),
            ("For the year", self.make_big),
        ]
        if not goal.get("done"):
            buttons.append(("Later >", self.do_later))
        self.add_buttons(*buttons, yellow=True)

    def show_edit_big(self):
        goal = self.big_goal()
        self.add_words("Change any words you like. It saves as you type.")
        self.add_edit(goal["id"], goal["name"])
        kind = breakdown.NAMES[breakdown.kind_of(goal)]
        self.add_buttons((f"Sounds like {kind}. Change?", self.rekind))
        self.add_buttons(
            ("Done", lambda: self.look_at("one big")),
            ("What for?", lambda: self.ask_what_for(goal["id"], "one big")),
            ("Move to his wall", self.move_to_life),
            yellow=True,
        )

    def add_edit(self, tag, name, is_step=False):
        field = QLineEdit(name)
        field.setMaxLength(60)
        field.setCursorPosition(0)  # show the start of a long name, not the end
        field.setFixedSize(LEFT - 10, 30)
        if is_step:
            field.setTextMargins(14, 0, 0, 0)
        field.textEdited.connect(lambda text: self.rename(tag, text))
        field.returnPressed.connect(self.focusNextChild)
        self.rows.addWidget(field)

    def rename(self, tag, text):
        """Only the words change, so the page can stay as it is while you type."""
        goals.rename(tag, " ".join(text.split()))
        self.goals = goals.on_the_map()
        self.show_land()
        self.tell_the_others()

    def make_big(self):
        big = goals.make_big(self.chosen)
        if big is None:
            self.say("big is full")
            return
        self.refresh()
        self.tell_the_others()
        self.look_at("one big", big=big)
        self.say("made big")

    # --- Put away ---

    def away_button(self):
        kept = len(goals.away())
        return [(f"Put away ({kept})", lambda: self.look_at("away"))] if kept else []

    def put_away(self, tag, then=None):
        """Off the page, but not gone. "then" is the page to go to after."""
        goals.put_away(tag)
        if then:
            self.view = then
        self.refresh()
        self.say("put away")
        self.tell_the_others()

    def show_away(self):
        self.add_words("You put these away. Click one to put it back.")
        rows = []
        for stamp, count in goals.fresh_starts().items():
            words = f"All of it, from {diary.in_short(stamp[:10])}"
            row = Entry(words, f"{count} things", is_chosen=False)
            row.picked.connect(lambda stamp=stamp: self.undo_fresh(stamp))
            rows.append(row)
        for note in goals.away():
            if note.get("fresh"):
                continue  # that's all one line
            name = note["item"]["name"]
            what = KEPT_FROM.get(note["what"], "")
            words = what + name
            row = Entry(words, "+ back", is_chosen=False)
            row.picked.connect(lambda tag=note["item"]["id"]: self.bring_back(tag))
            rows.append(row)
        self.add_scroll(rows, 220)
        if not rows:
            return
        button = QPushButton("Delete all of these")
        button.clicked.connect(lambda: self.forget_away(button))
        self.rows.addWidget(button)

    def bring_back(self, tag):
        self.say("back again" if goals.bring_back(tag) else "no room")
        words = self.words.text()
        self.refresh()
        self.words.setText(words)
        self.tell_the_others()

    def forget_away(self, button):
        if self.sure:
            goals.forget_away()
            self.look_at("big")
        else:
            self.sure = True
            button.setText("Sure? This can't be undone. Click again")
