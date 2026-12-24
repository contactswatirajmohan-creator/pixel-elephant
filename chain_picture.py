"""Draws the stairs with the five sizes of goals, and the lines of the tree below it."""

import random
from datetime import date

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QImage, QPainter, QPixmap
from PySide6.QtWidgets import QWidget

import chain
import goals
import habits
import months
import sun
from habit_list import BOX, HOVER, draw_box
from land import ACROSS, DARK, FONT, HERO, LABELS, ZOOM, Land, blocks
from map_rows import SMALL, elided, when_words
from pixels import INK, LINK, PIXEL

COLOURS = {
    "life": "#f9dd7a",  # like the note on his wall
    "year": "#f0b0a8",
    "month": "#a9cdea",
    "week": "#b3d9a8",
    "day": "#d8caf0",
    "habit": "#d8caf0",
}
CHIPS = {level: level.upper() for level in COLOURS}
TALL = 56  # how tall the picture is
STAIR = ACROSS // len(chain.LEVELS)
TOPS = (33, 38, 43, 48, 52)  # where each stair is, counted from the top

WIDE = 828  # how wide the tree is
ROW = 31
STEP_IN = 24  # how much further in each size starts
CHIP = 54
CHIP_FONT = QFont("Menlo", 9, QFont.Weight.Bold)
MIDDLE = Qt.AlignmentFlag.AlignVCenter
CENTRE = Qt.AlignmentFlag.AlignCenter
ADD = 116  # how wide the "+" button is
WHAT_FOR = 86
NUMBERS = 74


def stair_words():
    """What each stair is called today."""
    return {
        "life": "1 Life",
        "year": f"2 Year: {months.goal_year()}",
        "month": f"3 Month: {months.name(months.this_month())}",
        "week": "4 This week",
        "day": f"5 Today: {date.fromisoformat(habits.today()):%A}",
    }


class Stairs(Land):
    """Big goals at the top, and today at the bottom. He walks up and down it."""

    picked_level = Signal(str)
    stride = 5

    def __init__(self):
        super().__init__()
        self.setFixedSize(ACROSS * ZOOM, TALL * ZOOM + LABELS)
        self.at = "day"
        self.put_him_at(self.at)

    def show_stairs(self):
        self.background = self.draw_background()
        self.update()

    def spot_of(self, level):
        level = level if level in chain.LEVELS else "day"
        return chain.LEVELS.index(level) * STAIR + (STAIR - HERO) // 2

    def visit(self, level):
        self.at = "day" if level == "habit" else level
        self.walk_to(self.at)

    def level_at(self, event):
        number = int(event.position().x() / ZOOM) // STAIR
        return chain.LEVELS[max(0, min(number, len(chain.LEVELS) - 1))]

    def mouseMoveEvent(self, event):
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        event.ignore()

    def mousePressEvent(self, event):
        self.picked_level.emit(self.level_at(event))

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, TALL, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        sky = sun.sky_now()
        for band, colour in enumerate(sun.bands(sky, 7)):
            painter.fillRect(0, band * 8, ACROSS, 9, QColor(colour))
        dice = random.Random(5)  # the same "random" stars every time
        for _ in range(50 if sky == sun.NIGHT else 0):
            spot = (dice.randrange(ACROSS), dice.randrange(30))
            painter.fillRect(*spot, 1, 1, QColor("#fdf8ec"))
        if sky != sun.NIGHT:
            for x, y in ((74, 9), (150, 5), (226, 12)):
                blocks(painter, "#fdf8ec", (x, y, 22, 3), (x + 5, y - 3, 11, 3))
        for number, level in enumerate(chain.LEVELS):
            x, top = number * STAIR, TOPS[number]
            wide = STAIR + (ACROSS % STAIR if number == len(TOPS) - 1 else 0)
            blocks(painter, "#3e3c4e", (x, top, wide, TALL))
            blocks(painter, COLOURS[level], (x, top + 1, wide, 3))
            blocks(painter, "#8d93ad", (x, top + 4, wide - 1, TALL))
            for brick in range(0, wide - 6, 11):
                for row in range(top + 7, TALL, 5):
                    left = x + brick + row % 2 * 4
                    blocks(painter, "#737993", (left, row, 5, 1))
        painter.end()
        return QPixmap.fromImage(picture.scaled(ACROSS * ZOOM, TALL * ZOOM))

    def draw_snow(self, painter):
        """Indoors or out, nobody's sure. No weather."""

    def draw_fog(self, painter):
        """The point of this page is that you can see everything."""

    def draw_him(self, painter):
        stair = min(int(self.he_is_at + HERO / 2) // STAIR, len(TOPS) - 1)
        self.stands_at = TOPS[stair] + 2
        super().draw_him(painter)

    def draw_labels(self, painter):
        top = TALL * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        for number, (level, words) in enumerate(stair_words().items()):
            box = QRect(number * STAIR * ZOOM, top, STAIR * ZOOM, LABELS)
            painter.setPen(QColor(COLOURS[level]))
            painter.drawText(box, CENTRE, words)


class Branch(QWidget):
    """One line of the tree: its size, its name, and a button to break it down."""

    folded = Signal(str)
    ticked = Signal(str)
    opened = Signal(str)
    asked = Signal(str)  # what is it for?
    added = Signal(str)  # something smaller that helps it

    def __init__(self, line, numbers=(0, 0), is_folded=False, is_ticked=False):
        super().__init__()
        self.line = line
        self.numbers = numbers
        self.is_folded = is_folded
        self.is_ticked = is_ticked
        self.mouse_x = None
        self.setMouseTracking(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setToolTip(line["name"])
        self.setFixedSize(WIDE - 12, ROW)

        level = line["level"]
        self.has_box = level in ("week", "day", "habit")
        self.smaller = chain.below(level) if not line["done"] else None
        self.is_loose = line["depth"] == 0 and level != "life" and not line["for"]
        self.arrow = 4 + line["depth"] * STEP_IN
        self.chip = self.arrow + 18
        self.name = self.chip + CHIP + 8 + (BOX + 8 if self.has_box else 0)
        self.add = self.width() - ADD
        self.what_for = self.add - WHAT_FOR
        self.side = self.what_for - NUMBERS if self.is_loose else self.add - NUMBERS

    def side_words(self):
        """How far it is, or its day."""
        done, total = self.numbers
        if self.line["level"] == "day" and self.line["done"]:
            is_today = self.line["done"] == habits.today()
            return "done" if is_today else f"done {when_words(self.line['done'])}"
        if self.line["level"] == "day":
            return self.line["about"] or when_words(goals.day_of(self.line["item"]))
        return f"{done} of {total}" if total > 1 or self.line["kids"] else ""

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.mouse_x is not None:
            painter.fillRect(self.rect(), HOVER)
        for depth in range(self.line["depth"]):  # a thin line down from each size
            left = 4 + depth * STEP_IN + 6
            painter.fillRect(left, 0, PIXEL, ROW, QColor("#e4d3a6"))
        if self.line["kids"]:
            self.draw_arrow(painter)
        level = self.line["level"]
        painter.fillRect(self.chip, 7, CHIP, 17, QColor(COLOURS[level]))
        painter.setFont(CHIP_FONT)
        painter.setPen(INK)
        painter.drawText(QRect(self.chip, 7, CHIP, 17), CENTRE, CHIPS[level])
        if self.has_box:
            draw_box(painter, self.chip + CHIP + 6, (ROW - BOX) // 2, self.is_ticked)

        painter.setFont(FONT)
        about = self.line["about"] if level != "day" else ""
        about = "reached" if level == "month" and self.line["done"] else about
        room = self.side - self.name - 8
        name = elided(self, FONT, self.line["name"], room)
        painter.drawText(QRect(self.name, 0, room, ROW), MIDDLE, name)
        painter.setPen(LINK)
        painter.setFont(SMALL)
        used = QFontMetrics(FONT, self).horizontalAdvance(name) + 12
        if about and room - used > 40:
            words = elided(self, SMALL, about, room - used)
            painter.drawText(QRect(self.name + used, 0, room, ROW), MIDDLE, words)
        side = QRect(self.side, 0, NUMBERS - 6, ROW)
        painter.drawText(side, MIDDLE, self.side_words())
        if self.is_loose:
            self.draw_button(painter, self.what_for, WHAT_FOR, "what for?", None)
        if self.smaller:
            words = f"+ {chain.SHORT[self.smaller]}"
            self.draw_button(painter, self.add, ADD, words, COLOURS[self.smaller])

    def draw_button(self, painter, left, wide, words, colour):
        box = QRect(left, 4, wide - 6, ROW - 8)
        is_over = self.mouse_x is not None and left <= self.mouse_x < left + wide
        painter.fillRect(box, INK if is_over else QColor("#b9a77a"))
        inside = QColor(colour) if colour else HOVER
        painter.fillRect(box.adjusted(1, 1, -1, -1), inside)
        painter.setPen(INK)
        painter.setFont(SMALL)
        painter.drawText(box, CENTRE, words)

    def draw_arrow(self, painter):
        """Pointing down when it's open, and to the right when it's folded."""
        for step in range(4):
            if self.is_folded:
                box = (self.arrow + 4 + step * 2, 8 + step * 2, 2, 14 - step * 4)
            else:
                box = (self.arrow + 1 + step * 2, 11 + step * 2, 14 - step * 4, 2)
            painter.fillRect(*box, INK)

    def mouseMoveEvent(self, event):
        self.mouse_x = event.position().x()
        self.update()

    def leaveEvent(self, event):
        self.mouse_x = None
        self.update()

    def mousePressEvent(self, event):
        x, tag = event.position().x(), self.line["id"]
        if self.smaller and x >= self.add:
            self.added.emit(tag)
        elif self.is_loose and self.what_for <= x < self.add:
            self.asked.emit(tag)
        elif self.line["kids"] and x < self.chip:
            self.folded.emit(tag)
        elif self.has_box and self.chip <= x < self.name:
            self.ticked.emit(tag)
        else:
            self.opened.emit(tag)
