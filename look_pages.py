"""The pages for looking back: a month week by week, and one week day by day."""

from datetime import date

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

import about_you
import glass
import habits
import look_back
import months
from calendar_pages import DAY_FONT, LETTERS, HabitWeek
from habit_list import HOVER
from map_page import STORY_FONT, bars_that_fit, cut_into_pages
from map_rows import FONT, LEFT, SMALL
from pixels import INK, LINK

SCALE = 2
GLASS = glass.WIDE * SCALE  # how wide one day's glass is
START = 62  # where Monday begins, after the date
COLUMN = 33  # how wide each day is
END = START + 7 * COLUMN
ROW = 35
NO_GLASS = QColor("#d8c9a0")  # the dot for a day that doesn't count
MIDDLE = Qt.AlignmentFlag.AlignCenter

# How full the week was, in his words. Each one is for this full, or less.
HOW_FULL = [
    (0, "A clean glass, waiting."),
    (0.25, "There's a splash in it."),
    (0.45, "It's getting on for half full."),
    (0.55, "Half full. I checked it from both sides."),
    (0.8, "It's more than half full."),
    (0.99, "It's nearly full. Mind the carpet."),
    (1, "It's full. Right to the top. There's a lemon."),
]


def in_words(part):
    return next(words for most, words in HOW_FULL if part <= most)


def draw_day(painter, x, y, part):
    """A glass for a day that counts, and a dot for one that doesn't."""
    if part is None:
        painter.fillRect(x + GLASS // 2 - 2, y + 20, 4, 4, NO_GLASS)
    else:
        glass.draw_glass(painter, x, y, part, SCALE)


class DayLetters(QWidget):
    """M T W T F S S, above the glasses."""

    def __init__(self):
        super().__init__()
        self.setFixedSize(LEFT, 18)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(SMALL)
        painter.setPen(LINK)
        for place, letter in enumerate(LETTERS):
            spot = QRect(START + place * COLUMN, 0, COLUMN, 18)
            painter.drawText(spot, MIDDLE, letter)
        spot = QRect(END + 6, 0, LEFT - END - 6, 18)
        painter.drawText(spot, MIDDLE, "for goals")


class WeekRow(QWidget):
    """One week of a month: seven glasses, and how much you did for your goals."""

    picked = Signal(str)

    def __init__(self, monday, days, count):
        super().__init__()
        self.monday = monday
        self.days = days
        self.count = count  # steps and goals finished
        self.hovering = False
        self.setToolTip("Open this week")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(LEFT, ROW)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering:
            painter.fillRect(self.rect(), HOVER)
        first = date.fromisoformat(self.monday)
        painter.setFont(SMALL)
        painter.setPen(INK)
        spot = QRect(4, 0, START - 4, ROW)
        words = f"{first.day} {first.strftime('%b')}"
        painter.drawText(spot, Qt.AlignmentFlag.AlignVCenter, words)
        for place, day in enumerate(self.days):
            x = START + place * COLUMN + (COLUMN - GLASS) // 2
            draw_day(painter, x, 1, day["part"])
        if self.count:
            painter.setFont(FONT)
            painter.setPen(LINK)
            spot = QRect(END + 6, 0, LEFT - END - 6, ROW)
            painter.drawText(spot, MIDDLE, f"{self.count} done")

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        self.picked.emit(self.monday)

    def mouseDoubleClickEvent(self, event):
        """If you double click December, the second click lands here. Ignore it."""


class WeekGlasses(QWidget):
    """Seven glasses in a row, with the date under each one."""

    picked = Signal()

    def __init__(self, days, can_click=False):
        super().__init__()
        self.days = days
        self.can_click = can_click
        if can_click:
            self.setToolTip("See this whole week")
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(LEFT, 52)

    def paintEvent(self, event):
        painter = QPainter(self)
        wide = LEFT // len(self.days)
        for place, day in enumerate(self.days):
            draw_day(painter, place * wide + (wide - GLASS) // 2, 0, day["part"])
            painter.setFont(DAY_FONT)
            painter.setPen(INK if day["part"] is not None else LINK)
            number = date.fromisoformat(day["day"]).day
            spot = QRect(place * wide, 33, wide, 16)
            painter.drawText(spot, MIDDLE, f"{LETTERS[place]} {number}")

    def mousePressEvent(self, event):
        if self.can_click:
            self.picked.emit()
        else:
            event.ignore()


class LookPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- A month ---

    def look_at_month(self, month):
        self.month_open = month
        self.look_at("look back")

    def show_look_back(self):
        month = self.month_open
        buttons = [("< Calendar", lambda: self.look_at("calendar"))]
        if month == months.this_month():
            buttons.append(("This month's goals", lambda: self.look_at("goals")))
        self.add_buttons(*buttons)
        self.rows.addWidget(DayLetters())
        for monday in look_back.mondays_in(month):
            sunday = look_back.add_days(monday, 6)
            count = len(look_back.finished(monday, sunday))
            row = WeekRow(monday, look_back.week_from(monday), count)
            row.picked.connect(self.open_week)
            self.rows.addWidget(row)

    def month_pages(self):
        """The month in bars: first your habits, then your goals."""
        month = self.month_open
        name = months.name(month)
        so_far = " so far" if month == months.this_month() else ""
        bars = [
            (habit, done, total, f"{done} of {total}")
            for habit, done, total in look_back.habits_in(
                f"{month}-01", look_back.last_day(month)
            )
        ]
        pages = self.pages_of_bars(f"Habits in {name}{so_far}, in days", bars)
        if not bars:
            pages = [self.words_page(f"Habits in {name}", "No habits in this one.")]
        bars = []
        for goal, done, total, reached in look_back.goals_in(month):
            words = "reached" if reached else f"{done} of {total}"
            bars.append((goal, max(done, reached), max(total, 1), words))
        title = f"Goals in {name}{so_far}, in steps"
        if bars:
            return pages + self.pages_of_bars(title, bars)
        words = "Nothing on the road in this one. Some months are for standing still."
        return [*pages, self.words_page(f"Goals in {name}", words)]

    def words_page(self, title, text):
        return {"kind": "look back", "title": title, "text": text}

    def pages_of_bars(self, title, bars):
        most = bars_that_fit(self.page)
        return [
            {**self.words_page(title, ""), "bars": bars[start : start + most]}
            for start in range(0, len(bars), most)
        ]

    # --- A week ---

    def open_week(self, monday):
        """Open a week, and keep the month behind it in step."""
        self.week_open = monday
        if monday not in look_back.mondays_in(self.month_open):
            self.month_open = min(monday[:7], months.this_month())
        self.look_at("one week")

    def show_one_week(self):
        monday = self.week_open
        days = look_back.week_from(monday)
        back = f"< {months.name(self.month_open)}"
        self.add_buttons(
            (back, lambda: self.look_at("look back")),
            ("Edit my habits", lambda: self.look_at("habits")),
        )
        self.rows.addWidget(WeekGlasses(days))
        rows = [self.habit_row(habit, days) for habit in self.habits_of(days)]
        self.add_scroll(rows, 172)
        after = look_back.add_days(monday, 7)
        buttons = [
            ("< week before", lambda: self.open_week(look_back.add_days(monday, -7)))
        ]
        if after <= habits.today():
            buttons.append(("week after >", lambda: self.open_week(after)))
        self.add_buttons(*buttons)

    def habits_of(self, days):
        """Your habits now, and any others that you ticked that week."""
        mine = about_you.read().get("habits") or []
        ticked = [habit for day in days for habit in day["done"]]
        return list(dict.fromkeys([*mine, *ticked]))

    def habit_row(self, habit, days):
        """Its seven squares. Click it to tick it for today, if today is one of them."""
        done = [
            None if day["part"] is None else habit in day["done"] for day in days
        ]
        dates = [day["day"] for day in days]
        is_mine = habit in (about_you.read().get("habits") or [])
        can_tick = is_mine and habits.today() in dates
        place = dates.index(habits.today()) if can_tick else None
        row = HabitWeek(habit, done, place)
        row.ticked.connect(self.ticked_habit)
        return row

    def week_pages(self):
        """How full the week was, and everything you finished in it."""
        monday = self.week_open
        sunday = look_back.add_days(monday, 6)
        first, last = date.fromisoformat(monday), date.fromisoformat(sunday)
        done, total = look_back.add_up(look_back.week_from(monday))
        title = f"{first.day} {first:%b} to {last.day} {last:%b}"
        if total:
            so_far = " so far" if sunday >= habits.today() else ""
            text = f"{in_words(done / total)} {done} of {total} ticks{so_far}."
        else:
            text = "We didn't know each other yet, or it hasn't happened."
        things = look_back.finished(monday, sunday)
        if things:
            text += "\n\nWhat you finished for your goals:"
        elif total:
            text += "\n\nNo steps finished this week. It still counts as a week."
        for day, name, is_goal in things:
            weekday = date.fromisoformat(day).strftime("%a")
            text += f"\n{weekday}: {name}" + (" (a whole goal!)" if is_goal else "")
        page = {**self.words_page(title, text), "glass": done / total if total else 0}
        box = self.page.words_box(page)
        letters = QFontMetrics(STORY_FONT, self.page)
        return [{**page, "text": part} for part in cut_into_pages(text, letters, box)]

    # --- The page on the right, for both ---

    def look_pages(self):
        return self.week_pages() if self.view == "one week" else self.month_pages()

    def read_look(self, number):
        pages = self.look_pages()
        self.reading = max(0, min(number, len(pages) - 1))
        self.look_total = len(pages)
        self.show_page(pages[self.reading], slowly=False)
