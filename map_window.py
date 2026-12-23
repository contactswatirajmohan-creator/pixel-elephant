"""Your month as a map: goals to walk to on the left, the story on the right."""

from datetime import date

from PySide6.QtCore import QRect, Qt, QTimer, Signal
from PySide6.QtGui import QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import diary
import goals
import habits
import safe_file
import story
from deck import Deck
from habit_list import BOX, HOVER, draw_box
from land import Land
from lines import MAP
from mac_desktop import app_in_use, give_back_focus, invite_typing, show_quietly
from meeting import STYLE
from pixels import INK, LINK, draw_paper, wrap_for

FILE = diary.FOLDER / "map.json"
MARGIN = 16
LEFT = 372  # how wide the goals side is
BELOW = 304  # how tall everything under the land is
FONT = QFont("Menlo", 12)
STORY_FONT = QFont("Menlo", 11)
TODAY = 62  # how wide the "today" button on a step is
REMOVE = 22
TYPING = 18  # milliseconds between letters when a new page appears

KINDS = {"scene": "CHAPTER ONE", "clue": "A CLUE", "letter": "A LETTER"}


def remember(**notes):
    """Keep where he is on the map, and which pages you have seen."""
    safe_file.write(FILE, {**safe_file.read(FILE), **notes})


class Step(QWidget):
    """One step. Tick it on the left, or put it on today's list on the right."""

    ticked = Signal(str)
    planned = Signal(str)
    removed = Signal(str)

    def __init__(self, step):
        super().__init__()
        self.step = step
        self.mouse_x = None
        self.setMouseTracking(True)  # so it knows where the mouse is hovering
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(step["name"])
        self.setFixedSize(LEFT, 29)

    def buttons_start(self):
        return self.width() - TODAY - REMOVE

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setFont(FONT)
        if self.mouse_x is not None:
            painter.fillRect(self.rect(), HOVER)
        draw_box(painter, 2, (self.height() - BOX) // 2, self.step.get("done"))

        middle = Qt.AlignmentFlag.AlignVCenter
        room = self.buttons_start() - BOX - 16
        letters = QFontMetrics(FONT, self)
        name = self.step["name"]
        name = letters.elidedText(name, Qt.TextElideMode.ElideRight, room)
        painter.setPen(INK)
        painter.drawText(QRect(BOX + 12, 0, room, self.height()), middle, name)

        painter.setPen(LINK)
        start = self.buttons_start()
        if not self.step.get("done"):
            words = "today *" if self.step.get("today") else "today?"
            painter.drawText(QRect(start, 0, TODAY, self.height()), middle, words)
        if self.mouse_x is not None:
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
        self.adding = False
        self.life_goals = []
        self.grab_point = None
        self.sure = False  # have you clicked "Take it off" once already?
        self.lines = {when: Deck(lines) for when, lines in MAP.items()}

        self.setWindowTitle("Pookie pie's map")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setStyleSheet(STYLE)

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

    def appear(self, life_goals, take_keyboard=True):
        """Show the map, and act out anything that happened while it was shut."""
        self.life_goals = life_goals
        notes = safe_file.read(FILE)
        self.adding = False
        self.refresh()
        self.land.put_him_at(notes.get("he is at"))
        self.say("no goals" if not self.goals else "opens")

        pages = len(story.pages())
        seen = notes.get("pages seen")
        seen = seen if isinstance(seen, int) else 0
        if pages > seen:
            self.turn(seen, slowly=True)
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
        self.land.show_goals(self.goals, self.chosen, clues)
        self.show_side()

    def say(self, moment):
        self.words.setText(self.lines[moment].draw())

    # --- The goals side ---

    def show_side(self):
        while self.rows.count():
            old = self.rows.takeAt(0).widget()
            if old is not None:
                old.hide()
                old.deleteLater()
        self.sure = False
        if self.adding or not self.goals:
            self.show_new_goal()
        else:
            self.show_goal(next(g for g in self.goals if g["id"] == self.chosen))
        for place in range(self.rows.count()):
            self.rows.itemAt(place).widget().show()  # now, so nothing flickers
        self.rows.addStretch()
        self.rows.activate()

    def show_new_goal(self):
        next_month = (int(habits.today()[5:7]) % 12) + 1
        name = date(2000, next_month, 1).strftime("%B")
        self.add_words(f"What do you want to get done before {name}?")
        self.field = self.add_field("Such as: convert that job", self.add_goal)
        used = [goal["name"] for goal in self.goals]
        ideas = [goal for goal in self.life_goals if goal not in used][:4]
        if ideas:
            self.add_words("Or start with something you told me about:")
        for idea in ideas:
            shorter = QFontMetrics(FONT, self).elidedText(
                idea, Qt.TextElideMode.ElideRight, LEFT - 70
            )
            button = QPushButton(f"+ {shorter}")
            button.clicked.connect(lambda _, name=idea: self.add_goal(name))
            self.rows.addWidget(button, alignment=Qt.AlignmentFlag.AlignLeft)
        if self.goals:
            back = QPushButton("< back")
            back.clicked.connect(lambda: self.choose(self.chosen))
            self.rows.addWidget(back, alignment=Qt.AlignmentFlag.AlignLeft)

    def show_goal(self, goal):
        self.field = None
        self.add_words(goal["name"])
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
        if len(self.goals) < goals.MOST_GOALS:
            another = QPushButton("+ new goal")
            another.clicked.connect(self.start_new_goal)
            line.addWidget(another)
        take_off = QPushButton("Take it off")
        take_off.clicked.connect(lambda: self.take_off(take_off, goal["id"]))
        line.addWidget(take_off)
        line.addStretch()
        self.rows.addWidget(buttons)

    def add_words(self, text):
        label = QLabel(text)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setWordWrap(True)
        label.setFixedWidth(LEFT)
        label.setContentsMargins(2, 2, 0, 5)
        self.rows.addWidget(label)

    def add_field(self, example, action):
        field = QLineEdit()
        field.setPlaceholderText(example)
        field.setMaxLength(60)
        field.setFixedSize(LEFT - 10, 32)
        field.returnPressed.connect(lambda: action(" ".join(field.text().split())))
        self.rows.addWidget(field)
        QTimer.singleShot(0, field, field.setFocus)
        return field

    # --- What you can do ---

    def choose(self, tag):
        self.chosen = tag
        self.adding = False
        self.refresh()

    def start_new_goal(self):
        self.adding = True
        self.show_side()

    def add_goal(self, name):
        tag = goals.add_goal(name)
        if tag:
            self.choose(tag)
            self.say("new goal")

    def add_step(self, name):
        if goals.add_step(self.chosen, name):
            self.refresh()
            self.say("new step")

    def plan_step(self, tag):
        self.say("planned" if goals.plan_for_today(tag) else "not today")
        self.refresh()
        self.changed.emit()

    def tick_step(self, tag):
        if goals.tick(tag):
            self.reward(tag, story.for_step(tag), "step done")
        else:
            self.say("undone")
            self.refresh()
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
            self.turn(len(story.pages()) - 1, slowly=True)

    def go_to(self, tag):
        self.land.walk_to(tag)
        self.land.celebrate()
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
        seen = safe_file.read(FILE).get("pages seen")
        seen = seen if isinstance(seen, int) else 0
        if self.number + 1 > seen:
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
