"""The calendar, the links between goals, and the page for your habits."""

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QFont, QPainter
from PySide6.QtWidgets import QHBoxLayout, QLineEdit, QPushButton, QWidget

import about_you
import goals
import habits
import look_back
import months
import week
from habit_list import HOVER, TICKED, draw_box
from map_rows import FONT, LEFT, SMALL, Entry, elided
from month_sets import draw_picture
from pixels import INK, LINK, PAPER, PIXEL

ACROSS = 4  # months in each row of the calendar
MONTH_WIDTH = LEFT // ACROSS
MONTH_HEIGHT = 74
DOT = 10  # a goal, on the calendar
DAY = 13  # a day, beside a habit
LETTERS = "MTWTFSS"
PAUSE = 2000  # milliseconds after your last letter, before a new name is kept
DAY_FONT = QFont("Menlo", 9)


class Calendar(QWidget):
    """Twelve months. A square for every goal in them, and a picture for the habits."""

    picked = Signal(str)

    def __init__(self, squares, skies):
        super().__init__()
        self.squares = squares  # for each month, whether each of its goals is done
        self.skies = skies  # and how full of habits it is
        self.over = None
        self.setMouseTracking(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(LEFT, -(-len(squares) // ACROSS) * MONTH_HEIGHT)

    def paintEvent(self, event):
        painter = QPainter(self)
        for place, (month, done) in enumerate(self.squares.items()):
            is_now = month == months.this_month()
            x = place % ACROSS * MONTH_WIDTH
            y = place // ACROSS * MONTH_HEIGHT
            box = QRect(x, y, MONTH_WIDTH - 6, MONTH_HEIGHT - 6)
            painter.fillRect(box, INK)
            colour = TICKED if month == self.over else HOVER
            painter.fillRect(box.adjusted(PIXEL, PIXEL, -PIXEL, -PIXEL), colour)
            painter.setFont(FONT)
            painter.setPen(INK)
            painter.drawText(x + 8, y + 20, months.short_name(month))
            painter.setFont(SMALL)
            painter.setPen(LINK if month != self.over else INK)
            below = "now" if is_now else month[:4]
            painter.drawText(x + 8, y + 35, below)
            if self.skies.get(month) is not None:
                draw_picture(
                    painter, box.right() - 34, y + 6, self.skies[month], month, 2
                )
            for number, is_done in enumerate(done):
                left = x + 8 + number * (DOT + 6)
                painter.fillRect(left, y + 46, DOT, DOT, INK)
                inside = TICKED if is_done else HOVER
                painter.fillRect(
                    left + PIXEL, y + 48, DOT - 2 * PIXEL, DOT - 2 * PIXEL, inside
                )

    def month_at(self, spot):
        across = min(int(spot.x()) // MONTH_WIDTH, ACROSS - 1)
        place = int(spot.y()) // MONTH_HEIGHT * ACROSS + across
        return list(self.squares)[min(place, len(self.squares) - 1)]

    def mouseMoveEvent(self, event):
        self.over = self.month_at(event.position())
        self.update()

    def leaveEvent(self, event):
        self.over = None
        self.update()

    def mousePressEvent(self, event):
        self.picked.emit(self.month_at(event.position()))


class HabitWeek(QWidget):
    """A habit, and a square for every day of a week that you did it."""

    ticked = Signal(str)

    def __init__(self, habit, days, today=None):
        super().__init__()
        self.today = today  # which square is today, if you can tick it here
        self.hovering = False
        if today is not None:
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.habit = habit
        self.days = days  # True, False, or None for a day that hasn't come yet
        self.setToolTip(habit)
        self.setFixedSize(LEFT - 12, 29)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering and self.today is not None:
            painter.fillRect(self.rect(), HOVER)
        start = self.width() - len(self.days) * (DAY + 4)
        painter.setFont(FONT)
        painter.setPen(INK)
        name = elided(self, FONT, self.habit, start - 14)
        painter.drawText(
            QRect(6, 0, start - 8, self.height()), Qt.AlignmentFlag.AlignVCenter, name
        )
        painter.setFont(DAY_FONT)
        for number, is_done in enumerate(self.days):
            box = QRect(start + number * (DAY + 4), 8, DAY, DAY)
            if number == self.today and not is_done:  # a box, asking to be ticked
                painter.fillRect(box, INK)
                painter.fillRect(box.adjusted(PIXEL, PIXEL, -PIXEL, -PIXEL), PAPER)
            elif is_done:
                painter.fillRect(box, INK)
                painter.fillRect(box.adjusted(PIXEL, PIXEL, -PIXEL, -PIXEL), TICKED)
            elif is_done is not None:
                painter.fillRect(box, HOVER)
            if not is_done:
                painter.setPen(LINK)
                painter.drawText(box, Qt.AlignmentFlag.AlignCenter, LETTERS[number])

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if self.today is not None:
            self.ticked.emit(self.habit)


def tick_icon(is_ticked):
    return lambda painter: draw_box(painter, 0, 0, is_ticked)


class CalendarPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- The calendar ---

    def show_calendar(self):
        first = months.after(months.this_month(), -11 if self.calendar_back else 0)
        shown = [months.after(first, by) for by in range(months.HOW_MANY)]
        if self.calendar_back:
            self.add_words("The months behind you. Click one to look back at it.")
        else:
            self.add_words("Click this month to look back, or a later one to plan it.")
        squares = {month: goals.squares(month) for month in shown}
        skies = {
            month: look_back.month_part(month)
            for month in shown
            if month <= months.this_month()
        }
        calendar = Calendar(squares, skies)
        calendar.picked.connect(self.open_month)
        self.rows.addWidget(calendar)
        other = "Months ahead >" if self.calendar_back else "Earlier months"
        self.add_buttons(
            ("< This month", lambda: self.look_at("goals")),
            (other, self.turn_calendar),
        )

    def turn_calendar(self):
        self.calendar_back = not self.calendar_back
        self.refresh()

    def open_month(self, month):
        self.month_open = month
        self.look_at("month" if month > months.this_month() else "look back")

    def show_month(self):
        month = self.month_open
        name = months.name(month)
        self.add_buttons(("< Calendar", lambda: self.look_at("calendar")))
        waiting = goals.waiting_for(month)
        is_now = month == months.this_month()
        if is_now:
            self.add_words(
                f"These want to start, but {name} is full. Finish one, or "
                "put one away, and the next one moves in."
            )
        else:
            words = f"{name} {month[:4]}"
            self.add_words(f"{words}. They'll be on your map when it starts.")
        rows = []
        for goal in waiting:
            row = Entry(goal["name"], "open >", is_chosen=False)
            row.picked.connect(lambda tag=goal["id"]: self.open_waiting(tag))
            rows.append(row)
        self.add_scroll(rows, 130)
        if not is_now and len(waiting) < goals.MOST_GOALS:
            example = f"What do you want to get done in {name}?"
            self.add_field(example, self.add_to_month)

    def add_to_month(self, name):
        tag = goals.add_goal(name, month=self.month_open)
        if tag:
            self.say("waits")
            self.tell_the_others()
            if goals.big_goals():
                self.waiting_open = tag
                self.ask_which_big(tag, then="month")
            else:
                self.refresh()
        return tag

    def open_waiting(self, tag):
        self.waiting_open = tag
        self.look_at("waiting goal")

    def waiting_goal(self):
        found = [goal for goal in goals.waiting() if goal["id"] == self.waiting_open]
        return found[0] if found else None

    def show_waiting_goal(self):
        goal = self.waiting_goal()
        month = goal["waiting"]
        self.month_open = month
        back = f"< {months.name(month)}"
        self.add_buttons((back, lambda: self.look_at("month")))
        self.add_edit(goal["id"], goal["name"])
        self.add_words(self.for_words(goal) or "It stands on its own.")
        rows = []
        for step in goal["steps"]:
            row = Entry(step["name"], "", is_chosen=False, can_remove=True)
            row.removed.connect(lambda tag=step["id"]: self.put_away(tag))
            rows.append(row)
        self.add_scroll(rows, 88)
        if len(goal["steps"]) < goals.MOST_STEPS:
            self.add_field("A first step, if you know one", self.add_waiting_step)
        self.add_buttons(
            ("Start it now", lambda: self.move_to_month(months.this_month())),
            ("What for?", lambda: self.ask_which_big(goal["id"], "waiting goal")),
            yellow=True,
        )
        buttons = []
        if months.before(month) > months.this_month():
            buttons.append(
                ("< month before", lambda: self.move_to_month(months.before(month)))
            )
        if months.after(month) in months.next_twelve():
            buttons.append(
                ("month after >", lambda: self.move_to_month(months.after(month)))
            )
        buttons.append(("Put away", lambda: self.put_away(goal["id"], "month")))
        self.add_buttons(*buttons)

    def add_waiting_step(self, name):
        tag = goals.add_step(self.waiting_open, name)
        if tag:
            self.refresh()
        return tag

    def move_to_month(self, month):
        """To another month, or onto the map if it's this one."""
        tag = self.waiting_open
        if not goals.wait_until(tag, month):
            self.say("month is full")
            return
        self.tell_the_others()
        if month == months.this_month():
            self.goals = goals.on_the_map()
            self.show_land()
            self.choose(tag)
            self.say("new goal")
        else:
            self.month_open = month
            self.refresh()
            self.say("waits")

    def do_later(self):
        """Take a goal off this month's road, and keep everything in it."""
        tag = self.chosen
        for month in months.next_twelve()[1:]:
            if goals.wait_until(tag, month):
                self.waiting_open = tag
                self.look_at("waiting goal")
                self.say("waits")
                self.tell_the_others()
                return

    def open_waiting_room(self):
        self.month_open = months.this_month()
        self.look_at("month")

    # --- Which goals does it belong to? ---

    def for_words(self, goal):
        """Such as "for: Write a book", or "for: Write a book + 1 more"."""
        names = [big["name"] for big in goals.bigs_of(goal)]
        more = f" + {len(names) - 1} more" if len(names) > 1 else ""
        return f"for: {names[0]}{more}" if names else ""

    def ask_which_big(self, tag, then):
        self.linking, self.after_linking = tag, then
        self.look_at("link goal")

    def ask_which_goal(self, tag, then):
        self.linking, self.after_linking = tag, then
        self.look_at("link step")

    def show_link_goal(self):
        goal = goals.find(self.linking)
        self.add_title(goal["name"])
        year = months.goal_year()
        self.add_words(f"Which goals for {year} does this help? Up to three, or none.")
        linked = [big["id"] for big in goals.bigs_of(goal)]
        self.add_links(goals.big_goals(), linked, goals.set_bigs)

    def show_link_big(self):
        goal = self.big_goal()
        self.add_title(goal["name"])
        self.add_words("What is it for, in the end? This is the note on his wall.")
        linked = [life["id"] for life in goals.lives_of(goal)]
        self.add_links(goals.life_goals(), linked, goals.set_lives, goal["id"])

    def ask_which_life(self):
        self.after_linking = "one big"
        self.look_at("link big")

    def show_link_step(self):
        step = goals.find(self.linking)
        self.add_edit(step["id"], step["name"])
        if not week.is_goal(step["id"]):
            self.show_link_task(step)
            return
        name = months.name(months.this_month())
        self.add_words(f"It's for this week. Which goals for {name} does it help?")
        open_goals = [goal for goal in self.goals if not goal.get("done")]
        linked = goals.homes_of(self.linking)
        buttons = self.buttons_for_task(self.linking)
        self.add_links(open_goals, linked, goals.set_homes, buttons=buttons)

    def show_link_task(self, step):
        """A task for one day. It helps the week, and the week helps the month."""
        homes = week.homes_of(step)
        linked = [goal["id"] for goal in homes]
        self.add_words("Which goals for this week does it help? Or none.")
        choices = week.choices(homes, but=step["id"])
        buttons = self.buttons_for_task(step["id"])
        self.add_week_links(choices, linked, goals.set_helps, step["id"], buttons)

    def add_week_links(self, choices, linked, save, about, buttons=()):
        """This week's goals, and a box to add one that's missing."""

        def add(name):
            tag = week.add(name)
            if tag is None:
                self.say("week is full")
            elif len(linked) < goals.MOST_LINKS:
                save(about, [*linked, tag])
            self.refresh()
            self.tell_the_others()
            return tag

        self.add_links(choices, linked, save, about, buttons, add)

    def add_links(self, choices, linked, save, about=None, buttons=(), add=None):
        """The goals to choose from. "about" is what they're for."""
        rows = []

        def change(tags):
            if len(tags) > goals.MOST_LINKS:
                self.say("three is plenty")
                return
            save(about or self.linking, tags)
            self.refresh()
            self.tell_the_others()

        for goal in choices:
            tag = goal["id"]
            is_linked = tag in linked
            tags = [t for t in linked if t != tag] if is_linked else [*linked, tag]
            row = Entry(goal["name"], "", is_linked, tick_icon(is_linked))
            row.picked.connect(lambda tags=tags: change(tags))
            rows.append(row)
        row = Entry("None. It stands on its own", "", not linked, tick_icon(not linked))
        row.picked.connect(lambda: change([]))
        rows.append(row)
        self.add_scroll(rows, 150 if add else 190)
        if add:
            self.add_field("Or add a goal for this week", add, box=about)
        self.add_buttons(("Done", self.finish_linking), *buttons, yellow=True)

    def finish_linking(self):
        self.look_at(self.after_linking)

    def show_sorting(self):
        """This week's goals, to put in better words or to link to the month."""
        self.add_words("Click one to change its words, or what it's for.")
        rows = []
        for step in week.plan():
            count = len(goals.homes_of(step["id"]))
            side = ("none", "1 goal")[count] if count < 2 else f"{count} goals"
            row = Entry(step["name"], side, is_chosen=False)
            row.picked.connect(
                lambda tag=step["id"]: self.ask_which_goal(tag, "sorting")
            )
            rows.append(row)
        self.add_scroll(rows, 220)
        self.add_buttons(("< This week", lambda: self.look_at("week")))

    # --- Habits ---

    def habit_rows(self):
        """Your habits, beside the week's goals."""
        rows = [self.heading("Habits (click one to tick it for today)")]
        days = look_back.week_from(week.monday())
        for habit in about_you.read().get("habits") or []:
            rows.append(self.habit_row(habit, days))
        return rows if len(rows) > 1 else []

    def show_habits(self):
        self.add_words("Click a habit to change its words. The x puts it away.")
        mine = about_you.read().get("habits") or []
        rows = []
        self.habit_names = list(mine)
        for place, habit in enumerate(mine):
            rows.append(self.habit_field(place, habit))
        self.add_scroll(rows, 186)
        if len(mine) < habits.MOST:
            self.add_field("Add a habit", self.add_habit)
        self.add_buttons(("Done", self.open_today), yellow=True)

    def habit_field(self, place, habit):
        field = QLineEdit(habit)
        field.setMaxLength(60)
        field.setCursorPosition(0)
        field.textEdited.connect(lambda text: self.rename_habit(place, text))
        remove = QPushButton("x")
        remove.setToolTip("Put away")
        remove.clicked.connect(lambda: self.put_habit_away(place))
        row = QWidget()
        row.setFixedSize(LEFT - 14, 31)
        line = QHBoxLayout(row)
        line.setContentsMargins(0, 0, 0, 0)
        line.addWidget(field, 1)
        line.addWidget(remove)
        return row

    def save_habits(self, names):
        about_you.write({**about_you.read(), "habits": names})
        self.tell_the_others()

    def add_habit(self, name):
        """Something for every day. Then he asks which goals it's for."""
        self.keep_habit_names()
        if not habits.add(name):
            self.say("no new habit")
            return None
        self.tell_the_others()
        if week.choices():
            then = "habits" if self.view == "habits" else "day"
            self.ask_habit_goal(name, then)
        else:
            self.refresh()
        self.say("new habit")
        return name

    def rename_habit(self, place, text):
        self.new_names[place] = " ".join(text.split())
        self.habit_timer.start(PAUSE)

    def keep_habit_names(self):
        """The old ticks come along. Two habits can't have the same name."""
        new_names, self.new_names = self.new_names, {}
        for place, name in new_names.items():
            if name and name not in self.habit_names:
                habits.rename(self.habit_names[place], name)
                goals.rename_habit(self.habit_names[place], name)
                self.habit_names[place] = name
                self.save_habits(list(self.habit_names))

    def put_habit_away(self, place):
        self.keep_habit_names()
        name = self.habit_names[place]
        goals.keep_habit(name)
        self.save_habits([habit for habit in self.habit_names if habit != name])
        self.refresh()
        self.say("put away")
