"""Your month as a map: goals to walk to on the left, the story on the right."""

from datetime import date

from PySide6.QtCore import QRect, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

import adventure
import diary
import goals
import habits
import life
import luck
import safe_file
import story
import week
from dares import COLOURS
from deck import Deck
from habit_list import BOX, HOVER, draw_box
from land import Land
from lines import HOW_LUCK_WORKS, LUCK_ENDING, MAP, NO_DOORS_BEFORE
from mac_desktop import app_in_use, give_back_focus, invite_typing, show_quietly
from meeting import STYLE
from pixels import INK, LINK, draw_door, draw_paper, draw_thing, wrap_for
from souvenirs import SOUVENIRS
from things_art import STAR

FILE = diary.FOLDER / "map.json"
MARGIN = 16
LEFT = 372  # how wide the goals side is
BELOW = 304  # how tall everything under the land is
FONT = QFont("Menlo", 12)
STORY_FONT = QFont("Menlo", 11)
TITLE_FONT = QFont("Menlo")
TITLE_FONT.setPixelSize(13)  # the size that STYLE uses for labels
TODAY = 62  # how wide the "today" button on a step is
REMOVE = 22
TYPING = 18  # milliseconds between letters when a new page appears

# The list you pick your week from can be long, so it scrolls
SCROLL = """
QScrollArea, QScrollArea > QWidget > QWidget { background: transparent; border: none; }
QScrollBar:vertical { background: #f6ecd0; width: 8px; }
QScrollBar::handle:vertical { background: #a06a00; min-height: 24px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; }
"""

SLOTS = 4  # souvenirs on each plank of the shelf
PLANK = 112  # how tall each part of the shelf is
WOOD = QColor("#c99b6b")

KINDS = {
    "scene": "CHAPTER ONE",
    "clue": "A CLUE",
    "letter": "A LETTER",
    "souvenir": "A SOUVENIR",
    "door": "BEHIND THE DOOR",
    "good": "SOMETHING GOOD",
    "luck": "YOUR LUCK",
    "life": "MEANWHILE, IN MY LIFE",
}
TABS = {
    "goals": "Goals",
    "week": "This week",
    "shelf": "Shelf",
    "luck": "Luck",
    "him": "Him",
}
OWN_PAGES = ("shelf", "luck", "him")  # these have their own page on the right


def remember(**notes):
    """Keep where he is on the map, and which pages you have seen."""
    safe_file.write(FILE, {**safe_file.read(FILE), **notes})


def pages_seen():
    seen = safe_file.read(FILE).get("pages seen")
    return seen if isinstance(seen, int) else 0


def has_news():
    """Is there a page of the story that you haven't read?"""
    return len(story.pages()) > pages_seen()


def knows_about_luck():
    return bool(safe_file.read(FILE).get("knows about luck"))


def knows_about_weeks():
    return bool(safe_file.read(FILE).get("knows about weeks"))


class Step(QWidget):
    """One step. Tick it on the left, or put it on today's list on the right."""

    ticked = Signal(str)
    planned = Signal(str)
    removed = Signal(str)
    can_remove = True

    def __init__(self, step, width=LEFT):
        super().__init__()
        self.step = step
        self.mouse_x = None
        self.setMouseTracking(True)  # so it knows where the mouse is hovering
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(step["name"])
        self.setFixedSize(width, 29)

    def is_ticked(self):
        return bool(self.step.get("done"))

    def side_words(self):
        if self.step.get("done"):
            return ""
        return "today *" if self.step.get("today") else "today?"

    def buttons_start(self):
        return self.width() - TODAY - REMOVE

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(FONT)
        if self.mouse_x is not None:
            painter.fillRect(self.rect(), HOVER)
        draw_box(painter, 2, (self.height() - BOX) // 2, self.is_ticked())

        middle = Qt.AlignmentFlag.AlignVCenter
        room = self.buttons_start() - BOX - 16
        letters = QFontMetrics(FONT, self)
        name = self.step["name"]
        name = letters.elidedText(name, Qt.TextElideMode.ElideRight, room)
        painter.setPen(INK)
        painter.drawText(QRect(BOX + 12, 0, room, self.height()), middle, name)

        painter.setPen(LINK)
        start = self.buttons_start()
        side = QRect(start, 0, TODAY + 10, self.height())
        painter.drawText(side, middle, self.side_words())
        if self.mouse_x is not None and self.can_remove:
            spot = QRect(start + TODAY, 0, REMOVE, self.height())
            painter.drawText(spot, Qt.AlignmentFlag.AlignCenter, "x")

    def mouseMoveEvent(self, event):
        self.mouse_x = event.position().x()
        self.update()

    def leaveEvent(self, event):
        self.mouse_x = None
        self.update()

    def mousePressEvent(self, event):
        x = event.position().x()
        if x >= self.buttons_start() + TODAY:
            self.removed.emit(self.step["id"])
        elif x >= self.buttons_start() and not self.step.get("done"):
            self.planned.emit(self.step["id"])
        else:
            self.ticked.emit(self.step["id"])


class Choice(Step):
    """A step you could pick for this week. Click anywhere to pick it."""

    def __init__(self, step, width):
        super().__init__(step, width)
        self.can_remove = goals.is_loose(step["id"])

    def is_ticked(self):
        return self.step.get("week") == week.monday()

    def side_words(self):
        return "last time" if week.is_left_over(self.step) else ""

    def mousePressEvent(self, event):
        if self.can_remove and event.position().x() >= self.width() - REMOVE:
            self.removed.emit(self.step["id"])
        else:
            self.ticked.emit(self.step["id"])


class Shelf(QWidget):
    """Two planks, with a space for every souvenir. Click one for its story."""

    picked = Signal(int)

    def __init__(self, things, chosen):
        super().__init__()
        self.things = things
        self.chosen = chosen
        self.across = LEFT // SLOTS
        rows = -(-len(SOUVENIRS) // SLOTS)  # divide, and round up
        self.setFixedSize(LEFT, rows * PLANK)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event):
        painter = QPainter(self)
        for number in range(len(SOUVENIRS)):
            x = number % SLOTS * self.across
            y = number // SLOTS * PLANK
            if number == self.chosen and number < len(self.things):
                painter.fillRect(x, y, self.across, PLANK - 10, HOVER)
            if number < len(self.things):
                souvenir, _ = self.things[number]
                painter.save()
                painter.translate(x + (self.across - 64) // 2, y + PLANK - 74)
                draw_thing(painter, souvenir["picture"], 4)
                painter.restore()
            else:
                painter.setFont(FONT)
                painter.setPen(LINK)
                spot = QRect(x, y, self.across, PLANK - 10)
                painter.drawText(spot, Qt.AlignmentFlag.AlignCenter, "?")
            painter.fillRect(x, y + PLANK - 10, self.across, 6, INK)
            painter.fillRect(x, y + PLANK - 8, self.across, 2, WOOD)

    def mousePressEvent(self, event):
        x, y = int(event.position().x()), int(event.position().y())
        number = y // PLANK * SLOTS + min(x // self.across, SLOTS - 1)
        if number < len(self.things):
            self.picked.emit(number)


class Entry(QWidget):
    """One line in a list: a goal, some luck, or part of his life. Click to open it."""

    picked = Signal()
    removed = Signal()

    def __init__(self, words, side, is_chosen, draw_icon=None, can_remove=False):
        super().__init__()
        self.words = words
        self.side = side  # the few words on the right
        self.is_chosen = is_chosen
        self.draw_icon = draw_icon
        self.can_remove = can_remove
        self.hovering = False
        self.setToolTip(words)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedSize(LEFT - 12, 29)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.is_chosen or self.hovering:
            painter.fillRect(self.rect(), HOVER)
        left = 6
        if self.draw_icon:
            painter.save()
            painter.translate(2, (self.height() - BOX) // 2)
            self.draw_icon(painter)
            painter.restore()
            left = BOX + 12
        painter.setFont(FONT)
        room = QRect(left, 0, self.width() - left - TODAY - REMOVE, self.height())
        words = QFontMetrics(FONT, self).elidedText(
            self.words, Qt.TextElideMode.ElideRight, room.width()
        )
        painter.setPen(INK)
        painter.drawText(room, Qt.AlignmentFlag.AlignVCenter, words)
        painter.setPen(LINK)
        side = QRect(room.right() + 6, 0, TODAY, self.height())
        painter.drawText(side, Qt.AlignmentFlag.AlignVCenter, self.side)
        if self.hovering and self.can_remove:
            spot = QRect(self.width() - REMOVE, 0, REMOVE, self.height())
            painter.drawText(spot, Qt.AlignmentFlag.AlignCenter, "x")

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if self.can_remove and event.position().x() >= self.width() - REMOVE:
            self.removed.emit()
        else:
            self.picked.emit()


def in_short(day):
    """Such as "21 Dec"."""
    day = date.fromisoformat(day)
    return f"{day.day} {day.strftime('%b')}"


def in_full(day):
    """Such as "21 December"."""
    day = date.fromisoformat(day)
    return f"{day.day} {day.strftime('%B')}"


class Page(QWidget):
    """One page of the story. A new page types itself out."""

    def __init__(self):
        super().__init__()
        self.page = None
        self.shown = 0  # how many letters you can see so far
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.type_more)

    def turn_to(self, page, slowly=False):
        self.page = page
        self.shown = 0 if slowly else len(page["text"])
        self.timer.stop()
        if slowly:
            self.timer.start(TYPING)
        self.update()

    def type_more(self):
        self.shown += 1
        if self.shown >= len(self.page["text"]):
            self.timer.stop()
        self.update()

    def mousePressEvent(self, event):
        self.shown = len(self.page["text"])  # a click finishes the page
        self.timer.stop()
        self.update()

    def words_box(self):
        return self.rect().adjusted(14, 48, -14, -6)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), HOVER)
        if self.page is None:
            return
        painter.setFont(STORY_FONT)
        painter.setPen(LINK)
        painter.drawText(14, 20, KINDS[self.page["kind"]])
        painter.setFont(FONT)
        painter.setPen(INK)
        painter.drawText(14, 38, self.page["title"])

        painter.setFont(STORY_FONT)
        box = self.words_box()
        text = self.page["text"]
        wrap = wrap_for(text, QFontMetrics(STORY_FONT, self), box.width())
        # The hidden letters keep their place, so words never jump to a new line
        painter.drawText(box, wrap, hide_after(text, self.shown))


def door_icon(colour):
    return lambda painter: draw_door(painter, colour, True, 2)


def star_icon(painter):
    draw_thing(painter, STAR, 2)


def hide_after(text, shown):
    """Finish the word you are on, so that it doesn't move while it is typed."""
    while 0 < shown < len(text) and not text[shown].isspace():
        shown += 1
    return text[:shown]


class MapWindow(QWidget):
    closed = Signal()
    changed = Signal()  # so that today's list can show the same thing

    def __init__(self):
        super().__init__()
        self.chosen = None
        self.view = "goals"  # all of them. Or "goal" for one, or any other page.
        self.reading = 0  # which line of your luck or his life you are reading
        self.souvenir = 0  # which one you are looking at on the shelf
        self.number = 0  # and which page of the story
        self.life_goals = []
        self.grab_point = None
        self.scrolled = 0  # how far down a long list you are
        self.sure = False  # have you clicked "Take it off" once already?
        self.lines = {when: Deck(lines) for when, lines in MAP.items()}

        self.setWindowTitle("Pookie pie's map")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setStyleSheet(STYLE + SCROLL)

        self.month = QLabel()
        self.words = QLabel()
        self.words.setWordWrap(True)
        close = QPushButton("Close")
        close.clicked.connect(self.close)
        top = QHBoxLayout()
        top.addWidget(self.month)
        top.addSpacing(14)
        top.addWidget(self.words, 1)
        top.addWidget(close)

        self.land = Land()
        self.land.picked_goal.connect(self.choose)

        self.side = QWidget()
        self.side.setFixedSize(LEFT, BELOW)
        self.rows = QVBoxLayout(self.side)
        self.rows.setContentsMargins(0, 0, 0, 0)
        self.rows.setSpacing(0)

        self.page = Page()
        self.earlier = QPushButton("< earlier")
        self.earlier.clicked.connect(lambda: self.turn(self.number - 1))
        self.count = QLabel()
        self.count.setFixedWidth(80)
        self.count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.later = QPushButton("later >")
        self.later.clicked.connect(lambda: self.turn(self.number + 1))
        turning = QHBoxLayout()
        turning.addWidget(self.earlier)
        turning.addStretch()
        turning.addWidget(self.count)
        turning.addStretch()
        turning.addWidget(self.later)
        right = QVBoxLayout()
        right.setSpacing(2)
        right.addWidget(self.page, 1)
        right.addLayout(turning)

        below = QHBoxLayout()
        below.setSpacing(MARGIN)
        below.addWidget(self.side)
        below.addLayout(right, 1)
        everything = QVBoxLayout(self)
        everything.setContentsMargins(MARGIN, 10, MARGIN, 12)
        everything.setSpacing(10)
        everything.addLayout(top)
        everything.addWidget(self.land)
        everything.addLayout(below)
        height = 10 + 38 + 10 + self.land.height() + 10 + BELOW + 12
        self.setFixedSize(self.land.width() + 2 * MARGIN, height)

    # --- Opening ---

    def appear(self, life_goals, take_keyboard=True, view=None):
        """Show the map, and act out anything that happened while it was shut."""
        self.life_goals = life_goals
        notes = safe_file.read(FILE)
        if view:
            self.view = view
        elif self.view in ("goal", "new goal") and not self.isVisible():
            self.view = "goals"  # start from the whole list
        if view:
            self.start_reading()
        self.refresh()
        self.land.put_him_at(notes.get("he is at"))
        self.greet()

        pages = len(story.pages())
        if self.view in OWN_PAGES:
            self.show_own_page()
        elif has_news():
            self.turn(pages_seen(), slowly=True)
        else:
            self.turn(pages - 1)

        if not self.isVisible():
            self.show()
            screen = self.screen().availableGeometry()
            self.move(screen.center() - self.rect().center())
        if take_keyboard:
            invite_typing(self)
            self.activateWindow()
        else:
            show_quietly(self)
        going_to = notes.get("going to")
        if going_to and going_to != notes.get("he is at"):
            QTimer.singleShot(700, self, lambda: self.go_to(going_to))

    def refresh(self):
        self.goals = goals.on_the_map()
        tags = [goal["id"] for goal in self.goals]
        if self.chosen not in tags:
            unfinished = [goal["id"] for goal in self.goals if not goal.get("done")]
            self.chosen = (unfinished or tags or [None])[0]
        today = date.fromisoformat(habits.today())
        self.month.setText(today.strftime("%B").upper())
        clues = sum(1 for page in story.pages() if page["kind"] == "clue")
        doors = [luck.kind_of(door) for door in luck.doors_this_month()]
        self.land.show_goals(self.goals, self.chosen, clues, doors)
        self.show_side()

    def say(self, moment):
        self.words.setText(self.lines[moment].draw())

    def greet(self):
        if self.view == "shelf":
            self.say("shelf" if adventure.shelf() else "empty shelf")
        elif self.view in ("planning", "luck", "him"):
            self.say(self.view)
        else:
            self.say("opens" if self.goals else "no goals")

    def show_own_page(self):
        if self.view == "shelf":
            self.show_newest()
        elif self.view == "luck":
            self.read_luck(self.reading)
        else:
            self.read_life(self.reading)

    # --- The goals side ---

    def show_side(self):
        while self.rows.count():
            old = self.rows.takeAt(0).widget()
            if old is not None:
                old.hide()
                old.deleteLater()
        self.sure = False
        if self.view == "week" and not week.plan():
            self.view = "planning"
        self.show_tabs()
        if self.view == "shelf":
            self.show_shelf()
        elif self.view == "luck":
            self.show_luck()
        elif self.view == "him":
            self.show_him()
        elif self.view == "planning":
            self.show_planning()
        elif self.view == "week":
            self.show_week()
        elif self.view == "new goal" or not self.goals:
            self.show_new_goal()
        elif self.view == "goals":
            self.show_all_goals()
        else:
            self.show_goal(next(g for g in self.goals if g["id"] == self.chosen))
        for place in range(self.rows.count()):
            self.rows.itemAt(place).widget().show()  # now, so nothing flickers
        self.rows.addStretch()
        self.rows.activate()

    def show_tabs(self):
        """The words at the top, to switch between goals, week and shelf."""
        belongs_to = {"goal": "goals", "new goal": "goals", "planning": "week"}
        now = belongs_to.get(self.view, self.view)
        tabs = []
        for view, words in TABS.items():
            words = f"[ {words} ]" if view == now else words
            tabs.append((words, lambda view=view: self.look_at(view)))
        self.add_buttons(*tabs)

    def look_at(self, view):
        had_own_page = self.view in OWN_PAGES
        self.view = view
        self.start_reading()
        self.refresh()
        if self.view in OWN_PAGES or self.view == "planning":
            self.greet()
        if self.view in OWN_PAGES:
            self.show_own_page()
        elif had_own_page:
            self.turn(self.number)  # back to the story

    def start_reading(self):
        self.reading = 0
        self.scrolled = 0

    def show_shelf(self):
        shelf = Shelf(adventure.shelf(), self.souvenir)
        shelf.picked.connect(self.show_souvenir)
        self.rows.addWidget(shelf)
        if not adventure.shelf():
            self.add_words("Have a really good week, and I'll go and find something.")

    def show_newest(self):
        things = adventure.shelf()
        if things:
            is_new = adventure.has_something_new()
            adventure.mark_as_seen()
            self.show_souvenir(len(things) - 1, slowly=is_new)

    def show_souvenir(self, number, slowly=False):
        self.souvenir = number
        thing, trip = adventure.shelf()[number]
        day = date.fromisoformat(trip["home"][:10])
        when = f"{day.day} {day.strftime('%B %Y')}"
        text = f"{thing['place']}, {when}.\n\n{thing['story']}\n\n{trip['why']}"
        page = {"kind": "souvenir", "title": thing["name"], "text": text}
        self.show_page(page, slowly)

    def show_page(self, page, slowly):
        """A page that isn't part of the story, so there's nothing to turn."""
        self.page.turn_to(page, slowly)
        self.count.setText("")
        self.earlier.setEnabled(False)
        self.later.setEnabled(False)
        self.show_side()

    # --- Your luck ---

    def show_luck(self):
        """Doors and good things on one list, in the order they happened."""
        count = len(luck.doors_this_month())
        month = date.fromisoformat(habits.today()).strftime("%B")
        self.add_words(f"{count} {'door' if count == 1 else 'doors'} open in {month}")
        self.field = self.add_field(
            "Something good that happened", self.add_good_thing, longest=90
        )
        rows = []
        for number, (kind, day, item) in enumerate(luck.timeline()):
            chosen = number == self.reading
            if kind == "door":
                colour = COLOURS[luck.kind_of(item)]
                row = Entry(item["dare"], in_short(day), chosen, door_icon(colour))
            else:
                when = in_short(day)
                row = Entry(item["text"], when, chosen, star_icon, can_remove=True)
                row.removed.connect(lambda tag=item["id"]: self.forget(tag))
            row.picked.connect(lambda number=number: self.read_luck(number))
            rows.append(row)
        self.add_scroll(rows, 196)

    def read_luck(self, number):
        self.reading = number
        timeline = luck.timeline()
        if not timeline:
            page = {"kind": "luck", "title": "How this works", "text": HOW_LUCK_WORKS}
            self.show_page(page, slowly=False)
            return
        kind, day, item = timeline[number]
        is_new = kind == "door" and not item.get("seen")
        if kind == "door":
            title = in_full(day)
            text = f"{item['dare']}. You did.\n\n{luck.behind(item)}"
            luck.mark_as_seen()
        else:
            title = in_full(day)
            text = f"{item['text']}\n\n{self.before(item)}"
        self.show_page({"kind": kind, "title": title, "text": text}, slowly=is_new)
        if is_new:
            self.changed.emit()

    def before(self, thing):
        doors = luck.doors_before(thing)
        if not doors:
            return NO_DOORS_BEFORE
        lines = [f"{in_short(door['day'])}: {door['dare']}" for door in doors]
        return "Before that, you'd opened:\n\n" + "\n".join(lines) + LUCK_ENDING

    def add_good_thing(self, text):
        if luck.add_good_thing(text):
            self.start_reading()
            self.say("good thing")
            self.land.celebrate()
            self.read_luck(0)

    def forget(self, tag):
        luck.remove_good_thing(tag)
        self.start_reading()
        self.read_luck(0)

    # --- His life ---

    def show_him(self):
        self.add_words("Things that happened to me. I'm fine.")
        rows = []
        episodes = life.episodes()[::-1]  # newest first
        for number, episode in enumerate(episodes):
            when = in_short(episode["day"])
            row = Entry(episode["title"], when, number == self.reading)
            row.picked.connect(lambda number=number: self.read_life(number))
            rows.append(row)
        self.add_scroll(rows, 228)

    def read_life(self, number):
        life.live()  # in case something has happened today
        self.reading = number
        episodes = life.episodes()[::-1]
        if not episodes:
            return
        is_new = number == 0 and life.has_news()
        life.mark_as_seen()
        self.show_page({**episodes[number], "kind": "life"}, slowly=is_new)
        if is_new:
            self.changed.emit()

    def show_week(self):
        steps = week.plan()
        done = sum(1 for step in steps if step.get("done"))
        self.add_words(f"{week.in_words()}: {done} of {len(steps)} done")
        for step in steps:
            row = Step(step)
            row.ticked.connect(self.tick_step)
            row.planned.connect(self.plan_step)
            row.removed.connect(self.pick_for_week)  # out of the week, not gone
            self.rows.addWidget(row)
        self.add_buttons(("Change my week", lambda: self.look_at("planning")))

    def show_planning(self):
        """Every step you could do, with a box to pick it for this week."""
        self.add_words("What matters this week? Three is plenty.")
        rows = []
        groups = [(goal["name"], goal["steps"]) for goal in self.goals]
        groups.append(("Odds and ends", goals.loose_steps()))
        live = [step["id"] for step in goals.live_steps()]
        for name, steps in groups:
            steps = [s for s in steps if s["id"] in live and not s.get("done")]
            if not steps:
                continue
            rows.append(self.heading(name))
            for step in steps:
                row = Choice(step, LEFT - 12)
                row.ticked.connect(self.pick_for_week)
                row.removed.connect(self.remove)
                rows.append(row)
        self.add_scroll(rows, 172)
        self.field = self.add_field("Or something else this week", self.add_loose)
        count = len(week.plan())
        if count:
            self.add_buttons((f"That's my week ({count})", self.finish_planning))

    def add_scroll(self, rows, height):
        """A list that can be longer than the space it has."""
        inside = QWidget()
        column = QVBoxLayout(inside)
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(0)
        for row in rows:
            column.addWidget(row)
        column.addStretch()
        area = QScrollArea()
        area.setWidget(inside)
        area.setWidgetResizable(True)
        area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        area.setFixedSize(LEFT, height)
        self.rows.addWidget(area)
        bar = area.verticalScrollBar()
        bar.rangeChanged.connect(lambda: bar.setValue(self.scrolled))
        bar.valueChanged.connect(self.remember_scroll)

    def remember_scroll(self, value):
        self.scrolled = value

    def add_buttons(self, *buttons):
        """A row of buttons. Each one has its words, and what it does."""
        row = QWidget()
        line = QHBoxLayout(row)
        line.setContentsMargins(0, 0, 0, 0)
        line.setSpacing(0)
        for words, action in buttons:
            button = QPushButton(words)
            button.clicked.connect(lambda _, action=action: action())
            if action == self.finish_planning:
                button.setObjectName("next")  # the yellow one
            line.addWidget(button)
        line.addStretch()
        self.rows.addWidget(row)

    def show_all_goals(self):
        """Everything you're working towards. Click one to open it."""
        rows = [self.heading("On your map this month")]
        for goal in self.goals:
            done = sum(1 for step in goal["steps"] if step.get("done"))
            side = f"{done} of {len(goal['steps'])}" if goal["steps"] else "start >"
            side = "reached" if goal.get("done") else side
            row = Entry(goal["name"], side, is_chosen=False)
            row.picked.connect(lambda tag=goal["id"]: self.choose(tag))
            rows.append(row)
        ideas = self.other_life_goals()
        if ideas:
            rows.append(self.heading("Your other goals, not on the map yet"))
        rows += [self.idea_row(name) for name in ideas]
        self.add_scroll(rows, 232)
        if len(self.goals) < goals.MOST_GOALS:
            self.add_buttons(("+ new goal", self.start_new_goal))

    def other_life_goals(self):
        """What you told him you want from life, and haven't put on the map."""
        used = [goal["name"] for goal in self.goals]
        return [name for name in self.life_goals if name not in used]

    def idea_row(self, name):
        row = Entry(name, "+ add", is_chosen=False)
        row.picked.connect(lambda: self.add_goal(name))
        return row

    def heading(self, words):
        label = QLabel(words)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setStyleSheet("color: #a06a00; padding: 4px 2px 0 2px;")
        label.setFixedSize(LEFT - 12, 24)
        return label

    def show_new_goal(self):
        next_month = (int(habits.today()[5:7]) % 12) + 1
        name = date(2000, next_month, 1).strftime("%B")
        self.add_words(f"What do you want to get done before {name}?")
        self.field = self.add_field("Such as: convert that job", self.add_goal)
        ideas = self.other_life_goals()
        if ideas:
            self.add_words("Or start with something you told me about:")
            self.add_scroll([self.idea_row(name) for name in ideas], 120)
        if self.goals:
            self.add_buttons(("< All goals", lambda: self.look_at("goals")))

    def show_way_round(self):
        """Back to the list, or on to the goal before or after this one."""
        buttons = [("< All goals", lambda: self.look_at("goals"))]
        if len(self.goals) > 1:
            buttons.append(("< previous", lambda: self.go_along(-1)))
            buttons.append(("next >", lambda: self.go_along(1)))
        self.add_buttons(*buttons)

    def go_along(self, by):
        """The next goal along the road. After the last comes the first."""
        tags = [goal["id"] for goal in self.goals]
        self.choose(tags[(tags.index(self.chosen) + by) % len(tags)])

    def show_goal(self, goal):
        self.field = None
        self.show_way_round()
        self.add_title(goal["name"])
        for step in goal["steps"]:
            row = Step(step)
            row.ticked.connect(self.tick_step)
            row.planned.connect(self.plan_step)
            row.removed.connect(self.remove)
            self.rows.addWidget(row)
        if not goal.get("done") and len(goal["steps"]) < goals.MOST_STEPS:
            example = "Add the next step"
            if not goal["steps"]:
                example = "What's the first small step?"
            self.field = self.add_field(example, self.add_step)

        buttons = QWidget()
        line = QHBoxLayout(buttons)
        line.setContentsMargins(0, 4, 0, 0)
        line.setSpacing(0)
        words = "Not done after all" if goal.get("done") else "I did it!"
        done = QPushButton(words)
        done.clicked.connect(lambda: self.tick_goal(goal["id"]))
        line.addWidget(done)
        take_off = QPushButton("Take it off")
        take_off.clicked.connect(lambda: self.take_off(take_off, goal["id"]))
        line.addWidget(take_off)
        line.addStretch()
        self.rows.addWidget(buttons)

    def add_title(self, name):
        """One line, however long the name is. Hover over it to read it all."""
        letters = QFontMetrics(TITLE_FONT, self)
        short = letters.elidedText(name, Qt.TextElideMode.ElideRight, LEFT - 8)
        self.add_words(short)
        self.rows.itemAt(self.rows.count() - 1).widget().setToolTip(name)

    def add_words(self, text):
        label = QLabel(text)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setWordWrap(True)
        label.setFixedWidth(LEFT)
        label.setContentsMargins(2, 2, 0, 5)
        self.rows.addWidget(label)

    def add_field(self, example, action, longest=60):
        field = QLineEdit()
        field.setPlaceholderText(example)
        field.setMaxLength(longest)
        field.setFixedSize(LEFT - 10, 32)
        field.returnPressed.connect(lambda: action(" ".join(field.text().split())))
        self.rows.addWidget(field)
        QTimer.singleShot(0, field, field.setFocus)
        return field

    # --- What you can do ---

    def choose(self, tag):
        self.chosen = tag
        self.look_at("goal")

    def start_new_goal(self):
        self.view = "new goal"
        self.show_side()

    def add_goal(self, name):
        tag = goals.add_goal(name)
        if tag:
            self.choose(tag)
            self.say("new goal")
        elif name:
            self.say("map is full")

    def add_step(self, name):
        if goals.add_step(self.chosen, name):
            self.refresh()
            self.say("new step")

    def plan_step(self, tag):
        self.say("planned" if goals.plan_for_today(tag) else "not today")
        self.refresh()
        self.changed.emit()

    def pick_for_week(self, tag):
        if not week.pick(tag):
            self.say("week is full")
            return
        self.refresh()
        self.changed.emit()

    def add_loose(self, name):
        tag = goals.add_loose(name)
        if tag:
            self.pick_for_week(tag)

    def finish_planning(self):
        self.look_at("week")
        self.say("week planned")

    def tick_step(self, tag):
        moment, found_page = week.finish_step(tag)
        if moment == "undone":
            self.say("undone")
            self.refresh()
        else:
            self.reward(tag, found_page, moment)
        self.changed.emit()

    def tick_goal(self, tag):
        if goals.tick(tag):
            self.reward(tag, story.for_goal(tag), "goal done")
        else:
            self.say("undone")
            self.refresh()
        self.changed.emit()

    def remove(self, tag):
        goals.remove(tag)
        self.say("removed")
        self.refresh()
        self.changed.emit()

    def take_off(self, button, tag):
        if self.sure:
            self.view = "goals"
            self.remove(tag)
        else:
            self.sure = True
            button.setText("Sure? Click again")

    def reward(self, tag, found_page, moment):
        """He walks there, the fog lifts, and the story moves on."""
        self.refresh()
        self.say(moment)
        self.go_to(tag)
        if found_page:
            self.turn(pages_seen(), slowly=True)  # the first one you haven't read

    def go_to(self, tag):
        self.land.celebrate()
        if not self.land.has_spot(tag):
            return  # odds and ends aren't on the road
        self.land.walk_to(tag)
        remember(**{"he is at": tag, "going to": tag})

    # --- The story side ---

    def turn(self, number, slowly=False):
        pages = story.pages()
        if not pages:
            return
        self.number = max(0, min(number, len(pages) - 1))
        self.page.turn_to(pages[self.number], slowly)
        self.count.setText(f"{self.number + 1} of {len(pages)}")
        self.earlier.setEnabled(self.number > 0)
        self.later.setEnabled(self.number < len(pages) - 1)
        if self.number + 1 > pages_seen():
            remember(**{"pages seen": self.number + 1})

    # --- The window itself ---

    def closeEvent(self, event):
        give_back_focus(app_in_use())
        self.closed.emit()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()

    def paintEvent(self, event):
        draw_paper(QPainter(self), 0, self.width(), self.height())

    def mousePressEvent(self, event):
        self.grab_point = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        self.grab_point = None
