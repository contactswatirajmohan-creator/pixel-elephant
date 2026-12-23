"""The pages for looking back: a month week by week, and one week day by day."""

from datetime import date

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

import about_you
import habits
import look_back
import month_art
import month_sets
import months
from calendar_pages import DAY_FONT, LETTERS, HabitWeek
from habit_list import HOVER
from map_page import NOTHING, STORY_FONT, bars_that_fit, cut_into_pages
from map_rows import FONT, LEFT, SMALL
from month_sets import fact_for, in_words, legend_pages
from pixels import INK, LINK

SCALE = 2
PICTURE = month_art.WIDE * SCALE  # how wide one day's picture is
START = 62  # where Monday begins, after the date
COLUMN = 33  # how wide each day is
END = START + 7 * COLUMN
ROW = 35
MIDDLE = Qt.AlignmentFlag.AlignCenter


def draw_day(painter, x, y, day):
    """Its picture if the day counts, and a dot if it doesn't."""
    if day["part"] is None:
        painter.fillRect(x + PICTURE // 2 - 2, y + 20, 4, 4, NOTHING)
    else:
        month_sets.draw_picture(painter, x, y, day["part"], day["day"], SCALE)


class DayLetters(QWidget):
    """M T W T F S S, above the pictures."""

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
    """One week of a month: seven pictures, and how much you did for your goals."""

    picked = Signal(str)  # the week
    picked_day = Signal(str)

    def __init__(self, monday, days, count):
        super().__init__()
        self.monday = monday
        self.days = days
        self.count = count  # steps and goals finished
        self.hovering = False
        self.setToolTip("Click a picture to open that day, or the date for the week")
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
            x = START + place * COLUMN + (COLUMN - PICTURE) // 2
            draw_day(painter, x, 1, day)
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
        place = (int(event.position().x()) - START) // COLUMN
        if 0 <= place < len(self.days) and self.days[place]["part"] is not None:
            self.picked_day.emit(self.days[place]["day"])
        else:
            self.picked.emit(self.monday)

    def mouseDoubleClickEvent(self, event):
        """If you double click December, the second click lands here. Ignore it."""


class WeekSky(QWidget):
    """Seven pictures in a row, with the date under each one. Click one for its day."""

    picked = Signal(str)

    def __init__(self, days, chosen=None):
        super().__init__()
        self.days = days
        self.chosen = chosen
        self.setToolTip("Click a picture to open that day")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(LEFT, 52)

    def paintEvent(self, event):
        painter = QPainter(self)
        wide = LEFT // len(self.days)
        for place, day in enumerate(self.days):
            if day["day"] == self.chosen:
                painter.fillRect(place * wide, 0, wide, self.height(), HOVER)
            draw_day(painter, place * wide + (wide - PICTURE) // 2, 0, day)
            painter.setFont(DAY_FONT)
            painter.setPen(INK if day["part"] is not None else LINK)
            number = date.fromisoformat(day["day"]).day
            spot = QRect(place * wide, 33, wide, 16)
            painter.drawText(spot, MIDDLE, f"{LETTERS[place]} {number}")

    def mousePressEvent(self, event):
        place = int(event.position().x()) // (LEFT // len(self.days))
        if place < len(self.days) and self.days[place]["day"] <= habits.today():
            self.picked.emit(self.days[place]["day"])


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
        buttons.append(("Legend", self.show_legend))
        self.add_buttons(*buttons)
        self.rows.addWidget(DayLetters())
        for monday in look_back.mondays_in(month):
            sunday = look_back.add_days(monday, 6)
            count = len(look_back.finished(monday, sunday))
            row = WeekRow(monday, look_back.week_from(monday), count)
            row.picked.connect(self.open_week)
            row.picked_day.connect(self.open_day)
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
        self.keep_in_step(monday)
        self.look_at("one week")

    def keep_in_step(self, monday):
        """The way back from a day is its week, and from a week it's its month."""
        self.week_open = monday
        if monday not in look_back.mondays_in(self.month_open):
            self.month_open = min(monday[:7], months.this_month())

    def show_one_week(self):
        monday = self.week_open
        days = look_back.week_from(monday)
        back = f"< {months.name(self.month_open)}"
        self.add_buttons(
            (back, lambda: self.look_at("look back")),
            ("Edit my habits", lambda: self.look_at("habits")),
            ("Legend", self.show_legend),
        )
        skies = WeekSky(days)
        skies.picked.connect(self.open_day)
        self.rows.addWidget(skies)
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
        row.ticked.connect(self.tick_for_today)
        return row

    def tick_for_today(self, habit):
        if self.is_from_yesterday():
            self.appear(take_keyboard=False)  # a new day has begun, so show it first
        else:
            self.ticked_habit.emit(habit)

    def is_from_yesterday(self):
        """Did a new day begin while the map was open?"""
        return self.isVisible() and self.shown_on != habits.today()

    def week_pages(self):
        """How far the week grew, and everything you finished in it."""
        monday = self.week_open
        sunday = look_back.add_days(monday, 6)
        first, last = date.fromisoformat(monday), date.fromisoformat(sunday)
        done, total = look_back.add_up(look_back.week_from(monday))
        title = f"{first.day} {first:%b} to {last.day} {last:%b}"
        if total:
            so_far = " so far" if sunday >= habits.today() else ""
            text = f"{in_words(done / total, monday)} {done} of {total} ticks{so_far}."
            text += "\n\n" + fact_for(done / total, monday)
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
        part = done / total if total else 0
        page = {**self.words_page(title, text), "sky": (part, monday)}
        box = self.page.words_box(page)
        letters = QFontMetrics(STORY_FONT, self.page)
        return [{**page, "text": part} for part in cut_into_pages(text, letters, box)]

    # --- The page on the right, for all three ---

    def show_legend(self):
        """What each picture means. Click it again to go back to reading."""
        if self.legend is None:
            self.read_legend(0)
        else:
            self.read_look(self.reading)

    def looking_at(self):
        """The day that decides which month's pictures the legend shows."""
        if self.view == "one day":
            return self.day_open
        return self.week_open if self.view == "one week" else self.month_open

    def read_legend(self, number):
        pages = legend_pages(self.looking_at())
        self.legend = max(0, min(number, len(pages) - 1))
        self.show_page(pages[self.legend], slowly=False)

    def leaf_look(self, by):
        if self.legend is None:
            self.read_look(self.reading + by)
        else:
            self.read_legend(self.legend + by)

    def place_in_look(self):
        if self.legend is None:
            return self.reading + 1, self.look_total
        return self.legend + 1, len(legend_pages(self.looking_at()))

    def look_pages(self):
        if self.view == "one day":
            return self.day_pages()
        return self.week_pages() if self.view == "one week" else self.month_pages()

    def read_look(self, number):
        self.legend = None
        pages = self.look_pages()
        self.reading = max(0, min(number, len(pages) - 1))
        self.look_total = len(pages)
        self.show_page(pages[self.reading], slowly=False)
