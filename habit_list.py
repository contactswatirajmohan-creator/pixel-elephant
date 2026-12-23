"""The little list of habits that opens beside the elephant."""

from datetime import date

from PySide6.QtCore import QRect, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QHBoxLayout, QLineEdit, QVBoxLayout, QWidget

from company import LENGTHS
from dares import COLOURS
from habits import MOST
from mac_desktop import bring_to_front, invite_typing
from meeting import STYLE
from month_art import WIDE
from month_sets import draw_picture
from pixels import INK, LINK, PIXEL, draw_door, draw_paper, wrap_for
from scrolling import scroll

WIDTH = 270
MARGIN = 14
SHORTEST = 100  # a list that scrolls is never shorter than this
BAR = 10  # how much room the scroll bar needs
GAP = 8  # between the list and the elephant
STAYS_OPEN = 60_000  # closes itself after a minute without you (1000 is one second)

TICKED = QColor("#f6c844")
HOVER = QColor("#f6ecd0")
FONT = QFont("Menlo", 12)
SMALL = QFont("Menlo", 10)
BOLD = QFont("Menlo", 11, QFont.Weight.Bold)

# The tick, drawn like the elephant: one letter for each pixel
TICK = [
    ".......",
    "......x",
    ".....xx",
    "x...xx.",
    "xx.xx..",
    ".xxx...",
    "..x....",
]
BOX = 11 * PIXEL
MIDDLE = Qt.AlignmentFlag.AlignVCenter
SQUARE = WIDE * PIXEL  # one day in the week


def draw_box(painter, x, y, ticked):
    """A square to tick, with or without its tick."""
    painter.fillRect(x, y, BOX, BOX, INK)
    inside = TICKED if ticked else QColor("#ffffff")
    painter.fillRect(x + PIXEL, y + PIXEL, BOX - 2 * PIXEL, BOX - 2 * PIXEL, inside)
    if ticked:
        for down, line in enumerate(TICK, start=2):
            for across, letter in enumerate(line, start=2):
                if letter == "x":
                    spot = (x + across * PIXEL, y + down * PIXEL)
                    painter.fillRect(*spot, PIXEL, PIXEL, INK)


class Row(QWidget):
    """One line of the list. Click anywhere on it."""

    clicked = Signal(str)

    def __init__(self, text, ticked=None, can_click=True, width=WIDTH - 2 * MARGIN):
        super().__init__()
        self.text = text
        self.ticked = ticked  # None means there is no box to tick
        self.can_click = can_click
        self.hovering = False
        if can_click:
            self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.left = 6 if ticked is None else BOX + 16
        space = QRect(0, 0, width - self.left - 4, 1000)
        letters = QFontMetrics(FONT, self)
        self.wrap = wrap_for(text, letters, space.width())
        words = letters.boundingRect(space, self.wrap, text)
        self.words = QRect(self.left, 6, space.width(), words.height())
        self.setFixedSize(width, max(BOX, words.height()) + 12)
        self.words.moveTop((self.height() - words.height()) // 2)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering:
            painter.fillRect(self.rect(), HOVER)
        painter.setFont(FONT)
        painter.setPen(LINK if self.ticked is None else INK)
        painter.drawText(self.words, self.wrap, self.text)
        if self.ticked is None:
            return

        draw_box(painter, 4, (self.height() - BOX) // 2, self.ticked)

    def enterEvent(self, event):
        self.hovering = self.can_click
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.can_click:
            self.clicked.emit(self.text)


class Heading(QWidget):
    """A few small words above a part of the list."""

    ticked = None  # there's nothing to tick

    def __init__(self, text, is_big=False):
        super().__init__()
        self.text = text
        self.is_big = is_big  # it begins a new part, with a line above it
        self.setFixedSize(WIDTH - 2 * MARGIN, 28 if is_big else 20)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.is_big:
            painter.fillRect(0, 3, self.width(), PIXEL, INK)
        painter.setFont(BOLD if self.is_big else SMALL)
        painter.setPen(INK if self.is_big else LINK)
        painter.drawText(self.rect().adjusted(4, 4, 0, 0), MIDDLE, self.text)


class BraveThing(QWidget):
    """One small brave thing. Its box is a door, and it opens when you've done it."""

    clicked = Signal()
    swapped = Signal()
    SWAP = 70  # how wide the "another?" button is

    def __init__(self, dare):
        super().__init__()
        self.dare = dare
        self.text = dare["name"]
        self.hovering = False
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        left = BOX + 16
        space = QRect(left, 21, WIDTH - 2 * MARGIN - left - 4, 1000)
        letters = QFontMetrics(FONT, self)
        self.wrap = wrap_for(self.text, letters, space.width())
        height = letters.boundingRect(space, self.wrap, self.text).height()
        self.words = QRect(left, 21, space.width(), height)
        self.setFixedSize(WIDTH - 2 * MARGIN, 21 + height + 8)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering:
            painter.fillRect(self.rect(), HOVER)
        painter.setFont(SMALL)
        painter.setPen(LINK)
        painter.drawText(BOX + 16, 15, "a small brave thing")
        if not self.dare["done"]:
            side = QRect(self.width() - self.SWAP, 0, self.SWAP - 4, 20)
            painter.drawText(side, Qt.AlignmentFlag.AlignRight | MIDDLE, "another?")
        painter.setFont(FONT)
        painter.setPen(INK)
        painter.drawText(self.words, self.wrap, self.text)
        painter.translate(4, (self.height() - BOX) // 2)
        draw_door(painter, COLOURS[self.dare["kind"]], self.dare["done"], PIXEL)

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        spot = event.position()
        is_swap = spot.y() < 21 and spot.x() >= self.width() - self.SWAP
        if is_swap and not self.dare["done"]:
            self.swapped.emit()
        else:
            self.clicked.emit()


class Week(QWidget):
    """Seven small pictures, one for each day. Each tick helps it grow."""

    day_clicked = Signal(str)

    def __init__(self, days, chosen):
        super().__init__()
        self.days = days
        self.chosen = chosen
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(WIDTH - 2 * MARGIN, 66)
        self.step = self.width() // len(days)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(FONT)
        for place, day in enumerate(self.days):
            x = place * self.step + (self.step - SQUARE) // 2
            is_chosen = day["day"] == self.chosen
            if is_chosen:
                painter.fillRect(place * self.step, 0, self.step, 60, HOVER)

            painter.setPen(LINK if is_chosen else INK)
            letter = date.fromisoformat(day["day"]).strftime("%a")[0]
            box = QRect(place * self.step, 4, self.step, 18)
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, letter)

            part = len(day["done"]) / day["total"] if day["done"] else 0
            draw_picture(painter, x, 24, part, day["day"], PIXEL)

    def mousePressEvent(self, event):
        place = int(event.position().x()) // self.step
        if place < len(self.days):
            self.day_clicked.emit(self.days[place]["day"])


def count_up(name, finished, everything):
    """Such as "Habits: 2 of 5", or "Habits: all done"."""
    total = len(everything)
    if not total:
        return name
    return f"{name}: " + ("all done" if finished == total else f"{finished} of {total}")


class Words(QWidget):
    """What the elephant says at the top of the list."""

    def __init__(self, text):
        super().__init__()
        self.text = text
        width = WIDTH - 2 * MARGIN
        space = QRect(0, 0, width - 8, 1000)
        letters = QFontMetrics(FONT, self)
        self.wrap = wrap_for(text, letters, space.width())
        height = letters.boundingRect(space, self.wrap, text).height()
        self.setFixedSize(width, height + 10)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(FONT)
        painter.setPen(INK)
        painter.drawText(self.rect().adjusted(4, 0, -4, 0), self.wrap, self.text)


class HabitList(QWidget):
    picked = Signal(str)  # you clicked a habit
    asked_for_habits = Signal()  # you have none yet, and want to choose some
    asked_for_world = Signal()
    asked_to_add = Signal()  # a task for today
    add_task = Signal(str)
    asked_to_add_habit = Signal()
    add_habit = Signal(str)
    ticked_free = Signal()  # there are no tasks today
    picked_home = Signal(str)  # a goal that the new task or habit is for
    picked_week = Signal()  # it belongs in this week's plan
    drop_task = Signal(str)  # take it off today's list
    asked_to_edit = Signal()  # to add, change or put away habits
    asked_to_look_back = Signal()
    asked_for_week = Signal()
    asked_for_day = Signal(str)  # its own page on the map
    asked_for_map = Signal()
    asked_for_plan = Signal()
    asked_for_shelf = Signal()
    asked_for_news = Signal()
    asked_for_door = Signal()  # to see what's behind the one you just opened
    asked_for_letters = Signal()
    asked_for_gifts = Signal()
    asked_for_him = Signal()  # to hear what he has been up to
    ticked_brave = Signal()
    swapped_brave = Signal()
    picked_step = Signal(str)  # you clicked a step from your map
    asked_for_today = Signal()
    picked_day = Signal(str)
    asked_for_company = Signal()
    start_company = Signal(str, int)  # what you are working on, and for how long
    stop_company = Signal()
    closed = Signal()

    def __init__(self):
        super().__init__()
        self.scrolled = 0  # how far down a long list you are
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.rows = QVBoxLayout(self)
        self.rows.setContentsMargins(MARGIN, MARGIN, MARGIN, MARGIN - 4)
        self.rows.setSpacing(0)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.close_if_forgotten)

    def show_today(
        self, words, habits, done, steps=(), links=None, has_company=False, brave=None
    ):
        self.clear()
        self.rows.addWidget(Words(words))
        links = links or {}
        if "found" in links:
            self.add_link(links["found"], self.asked_for_map.emit)
        if "world" in links:
            self.add_link(links["world"], self.asked_for_world.emit)
        if "shelf" in links:
            self.add_link(links["shelf"], self.asked_for_shelf.emit)
        if "gift" in links:
            self.add_link(links["gift"], self.asked_for_gifts.emit)
        if "letter" in links:
            self.add_link(links["letter"], self.asked_for_letters.emit)
        if "him" in links:
            self.add_link(links["him"], self.asked_for_him.emit)
        finished = sum(1 for step in steps if step.get("done"))
        title = count_up("TASKS, just today", finished, steps)
        self.rows.addWidget(Heading(title, is_big=True))
        if not steps:
            row = Row("No tasks today", ticked="free" in links)
            row.clicked.connect(lambda _: self.ticked_free.emit())
            self.rows.addWidget(row)
        for step in steps:
            row = Row(step["name"], ticked=bool(step.get("done")))
            row.clicked.connect(lambda _, tag=step["id"]: self.picked_step.emit(tag))
            self.rows.addWidget(row)
        self.add_link("+ Add a task", self.asked_to_add.emit)
        if "plan" in links:
            self.add_link(links["plan"], self.asked_for_plan.emit)
        finished = sum(1 for habit in habits if habit in done)
        title = count_up("HABITS, every day", finished, habits)
        self.rows.addWidget(Heading(title, is_big=True))
        for habit in habits:
            row = Row(habit, ticked=habit in done)
            row.clicked.connect(self.picked)
            self.rows.addWidget(row)
        if len(habits) < MOST:
            self.add_link("+ Add a habit", self.asked_to_add_habit.emit)
        if habits:
            self.add_pair(
                ("Edit habits >", self.asked_to_edit.emit),
                ("This week >", self.asked_for_week.emit),
            )
        else:
            self.add_link("Choose some habits >", self.asked_for_habits.emit)
        if brave:
            row = BraveThing(brave)
            row.clicked.connect(self.ticked_brave)
            row.swapped.connect(self.swapped_brave)
            self.rows.addWidget(row)
        if "door" in links:
            self.add_link(links["door"], self.asked_for_door.emit)
        self.add_pair(
            ("Your map >", self.asked_for_map.emit),
            ("Today's news >", self.asked_for_news.emit),
        )
        close = ("Close", self.close)
        if has_company:
            self.add_pair(("Stop sitting with me", self.stop_company.emit), close)
        elif "away" not in links:
            self.add_pair(("Sit with me >", self.asked_for_company.emit), close)
        else:
            self.add_link(*close)
        self.finish(has_close=True)

    def show_week(self, words, days, chosen=None):
        """The last seven days. If you chose one, also show what you did."""
        self.clear()
        week = Week(days, chosen)
        week.day_clicked.connect(self.picked_day)
        self.rows.addWidget(week)
        self.rows.addWidget(Words(words))
        for day in days:
            if day["day"] == chosen:
                for habit in day["done"]:
                    self.rows.addWidget(Row(habit, ticked=True, can_click=False))
        if chosen:
            see = lambda: self.asked_for_day.emit(chosen)  # noqa: E731
            self.add_link("See that whole day >", see)
        self.add_link("Every week so far >", self.asked_to_look_back.emit)
        self.add_link("Edit my habits >", self.asked_to_edit.emit)
        self.add_link("< Today", self.asked_for_today.emit)
        self.finish()

    def show_company(self, words):
        """Ask what you are working on, and for how long."""
        self.clear()
        self.rows.addWidget(Words(words))
        field = self.add_field("Such as: the hard email")

        def start(minutes):
            self.start_company.emit(" ".join(field.text().split()), minutes)

        field.returnPressed.connect(lambda: start(25))
        for minutes in LENGTHS:
            self.add_link(f"{minutes} minutes", lambda m=minutes: start(m))
        self.add_link("< Today", self.asked_for_today.emit)
        self.finish()
        self.start_typing(field)

    def show_adding(self, words, steps):
        """A box for a new task, and a way to take one off today's list."""
        self.clear()
        self.rows.addWidget(Words(words))
        field = self.add_box("Such as: call the bank", self.add_task)
        waiting = [step for step in steps if not step.get("done")]
        if waiting:
            self.rows.addWidget(Heading("Not today after all? Click it."))
        for step in waiting:
            drop = lambda tag=step["id"]: self.drop_task.emit(tag)  # noqa: E731
            self.add_link(f"x {step['name']}", drop)
        self.add_link("< Today", self.asked_for_today.emit)
        self.finish()
        self.start_typing(field)

    def show_adding_habit(self, words):
        self.clear()
        self.rows.addWidget(Words(words))
        field = self.add_box("Such as: read ten pages", self.add_habit)
        self.add_link("< Today", self.asked_for_today.emit)
        self.finish()
        self.start_typing(field)

    def show_asking(self, words, groups, chosen, in_week=None):
        """What is it for? Tick one goal, a few, or none of them."""
        self.clear()
        self.rows.addWidget(Words(words))
        for title, choices in groups:
            if choices:
                self.rows.addWidget(Heading(title))
            for goal in choices:
                row = Row(goal["name"], ticked=goal["id"] in chosen)
                row.clicked.connect(lambda _, t=goal["id"]: self.picked_home.emit(t))
                self.rows.addWidget(row)
        if in_week is not None:  # None means that you haven't planned this week
            self.rows.addWidget(Heading("And this week?"))
            row = Row("Part of my week's plan", ticked=in_week)
            row.clicked.connect(lambda _: self.picked_week.emit())
            self.rows.addWidget(row)
        words = "Done >" if chosen or in_week else "None, and that's fine >"
        self.add_link(words, self.asked_for_today.emit)
        self.finish()

    # --- Building a page ---

    def add_box(self, example, signal):
        """A box to type in, and a line to click when you've finished."""
        field = self.add_field(example)

        def add():
            name = " ".join(field.text().split())
            if name:
                signal.emit(name)

        field.returnPressed.connect(add)
        self.add_link("Add it", add)
        return field

    def add_field(self, example):
        field = QLineEdit()
        field.setStyleSheet(STYLE)
        field.setPlaceholderText(example)
        field.setMaxLength(60)
        field.setFixedSize(WIDTH - 2 * MARGIN, 34)
        field.textChanged.connect(lambda: self.timer.start(STAYS_OPEN))
        self.rows.addWidget(field)
        return field

    def start_typing(self, field):
        invite_typing(self)
        self.activateWindow()  # so that Qt knows about it too
        field.setFocus()

    def clear(self):
        while self.rows.count():
            old = self.rows.takeAt(0).widget()
            old.hide()
            old.deleteLater()

    def add_link(self, text, action):
        row = Row(text)
        row.clicked.connect(lambda _: action())
        self.rows.addWidget(row)

    def add_pair(self, first, second):
        """Two links side by side, so that the list stays short."""
        both = QWidget()
        line = QHBoxLayout(both)
        line.setContentsMargins(0, 0, 0, 0)
        line.setSpacing(0)
        letters = QFontMetrics(FONT, self)
        whole = WIDTH - 2 * MARGIN
        needed = [letters.horizontalAdvance(text) + 14 for text, _ in (first, second)]
        left = max(needed[0], min(whole // 2, whole - needed[1]))
        for (text, action), width in ((first, left), (second, whole - left)):
            row = Row(text, width=width)
            row.clicked.connect(lambda _, action=action: action())
            line.addWidget(row)
        both.setFixedSize(whole, max(row.height() for row in both.findChildren(Row)))
        self.rows.addWidget(both)

    def finish(self, has_close=False):
        """Add the last line, and make the window fit what is in it."""
        if not has_close:
            self.add_link("Close", self.close)
        rows = [self.rows.itemAt(place).widget() for place in range(self.rows.count())]
        height = 2 * MARGIN - 4 + sum(row.height() for row in rows)
        too_much = height - (self.screen().availableGeometry().height() - 2 * GAP)
        if too_much > 0:
            height -= self.squeeze(rows, too_much)
        for row in rows:
            row.show()
        self.setFixedSize(WIDTH, height)
        self.update()
        self.timer.start(STAYS_OPEN)

    def squeeze(self, rows, too_much):
        """The list won't fit on the screen, so make what you tick scroll."""
        ticks = [row for row in rows if getattr(row, "ticked", None) is not None]
        if not ticks:
            return 0
        first, last = rows.index(ticks[0]), rows.index(ticks[-1])
        middle = rows[first : last + 1]
        full = sum(row.height() for row in middle)
        height = max(full - too_much, SHORTEST)
        width = WIDTH - 2 * MARGIN + BAR
        for row in middle:
            self.rows.removeWidget(row)  # or it would belong to two lists at once
        area = scroll(
            middle, width, height, lambda: self.scrolled, self.remember_scroll
        )
        self.rows.insertWidget(first, area)
        area.show()
        return full - height

    def remember_scroll(self, value):
        self.scrolled = value

    # --- Where it goes ---

    def open_beside(self, elephant):
        self.scrolled = 0
        self.stay_beside(elephant)
        self.show()
        self.stay_beside(elephant)  # appearing can nudge a window
        bring_to_front(self)

    def stay_beside(self, elephant):
        """On the right of the elephant, or on the left when there is no room."""
        screen = elephant.screen().availableGeometry()
        x = elephant.x() + elephant.width() + GAP
        if x + self.width() > screen.right():
            x = elephant.x() - self.width() - GAP
        lowest = screen.bottom() - self.height() - 4
        y = max(screen.top() + 4, min(elephant.y(), lowest))
        self.move(x, y)

    def close_if_forgotten(self):
        if self.underMouse():
            self.timer.start(STAYS_OPEN)
        else:
            self.close()

    def closeEvent(self, event):
        self.timer.stop()
        self.closed.emit()

    def paintEvent(self, event):
        draw_paper(QPainter(self), 0, self.width(), self.height())
