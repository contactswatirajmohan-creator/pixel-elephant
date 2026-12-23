"""The rows on the left of the map: goals, steps, progress bars and the shelf."""

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

import goals
import week
from habit_list import BOX, HOVER, TICKED, draw_box
from pixels import INK, LINK, PIXEL, draw_door, draw_thing
from souvenirs import SOUVENIRS
from things_art import STAR

LEFT = 372  # how wide this side is
FONT = QFont("Menlo", 12)
SMALL = QFont("Menlo", 10)
TODAY = 62  # how wide the "today" button on a step is
REMOVE = 22
BAR_WIDTH = 170
BAR_HEIGHT = 10
MOST_BLOCKS = 14  # with more steps than this, a block stands for a few of them

SLOTS = 4  # souvenirs on each plank of the shelf
PLANK = 112  # how tall each part of the shelf is
WOOD = QColor("#c99b6b")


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

    def stay_still(self):
        """There's nothing behind it, so it shouldn't look like a button."""
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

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


class Progress(QWidget):
    """A name with a progress bar under it. Click it to open it."""

    picked = Signal()

    def __init__(self, words, done, total, about="", can_click=True):
        super().__init__()
        self.words = words
        self.done = done
        self.total = total
        self.about = about  # a few small words after the numbers
        self.can_click = can_click
        self.hovering = False
        self.setToolTip(words)
        self.setFixedSize(LEFT - 12, 44)
        if can_click:
            self.setCursor(Qt.CursorShape.PointingHandCursor)

    def numbers(self):
        if not self.total:
            return self.about or "no steps yet"
        numbers = f"{self.done} of {self.total}"
        return f"{numbers}, {self.about}" if self.about else numbers

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering and self.can_click:
            painter.fillRect(self.rect(), HOVER)
        painter.setFont(FONT)
        painter.setPen(INK)
        room = self.width() - 12
        words = elided(self, FONT, self.words, room)
        painter.drawText(QRect(6, 2, room, 22), Qt.AlignmentFlag.AlignVCenter, words)

        draw_bar(painter, 6, 27, self.done, self.total)
        painter.setFont(SMALL)
        painter.setPen(LINK)
        left = 6 + BAR_WIDTH + 10
        room = self.width() - left - 4
        words = elided(self, SMALL, self.numbers(), room)
        spot = QRect(left, 22, room, 20)
        painter.drawText(spot, Qt.AlignmentFlag.AlignVCenter, words)

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if self.can_click:
            self.picked.emit()
        else:
            event.ignore()


def elided(widget, font, words, room):
    """The words, with "..." at the end if they don't fit."""
    letters = QFontMetrics(font, widget)
    return letters.elidedText(words, Qt.TextElideMode.ElideRight, room)


def draw_bar(painter, x, y, done, total):
    """One block for every step, and a yellow one for every step you've done."""
    blocks = min(max(total, 1), MOST_BLOCKS)
    full = done if total <= MOST_BLOCKS else int(blocks * done / total)
    painter.fillRect(x, y, BAR_WIDTH, BAR_HEIGHT, INK)
    inside = BAR_WIDTH - PIXEL
    for block in range(blocks):
        start = x + PIXEL + inside * block // blocks
        end = x + PIXEL + inside * (block + 1) // blocks - PIXEL
        colour = TICKED if block < full else HOVER
        painter.fillRect(start, y + PIXEL, end - start, BAR_HEIGHT - 2 * PIXEL, colour)


def door_icon(colour):
    return lambda painter: draw_door(painter, colour, True, 2)


def envelope_icon(is_his):
    """Yellow ones are from him, and pale ones are yours."""

    def draw(painter):
        painter.fillRect(0, 2, 18, 13, INK)
        painter.fillRect(2, 4, 14, 9, TICKED if is_his else HOVER)
        for step in range(4):  # the flap, going down to the middle and up again
            painter.fillRect(2 + 2 * step, 4 + step, 2, 2, INK)
            painter.fillRect(14 - 2 * step, 4 + step, 2, 2, INK)

    return draw


def star_icon(painter):
    draw_thing(painter, STAR, 2)
