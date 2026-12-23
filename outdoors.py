"""What the two views of the outdoors share: small pictures, name tags, and a button."""

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import QPushButton

from land import CREAM, DARK, DOWN, FONT, LABELS, YELLOW, Land
from land import ZOOM as BIG
from park_drawings import SIZES
from park_friends import FRIENDS, THINGS_TO_DO

ZOOM = 2  # smaller than the street, so there's room for more friends
WIDE, TALL = 414, 150
TAG_FONT = QFont("Menlo", 9)
QUIET = QColor("#a9a4bd")
GO_UP, COME_DOWN = "See it from above", "See it from the front"


class ViewButton(QPushButton):
    """The button at the top of the picture that takes you to the other view."""

    def __init__(self, words, picture):
        super().__init__(words, picture)
        self.setObjectName("tab")
        self.setCursor(Qt.CursorShape.PointingHandCursor)

    def showEvent(self, event):
        """Only now does it know how big its letters are."""
        self.adjustSize()
        self.move((self.parent().width() - self.width()) // 2, 8)
        super().showEvent(event)


class Outdoors(Land):
    """Like the land, but zoomed out. Point at something and it tells you what it is."""

    picked = Signal(str)
    zoom = ZOOM
    hint = "Click a friend, or something to play on"
    size = 1  # how big everyone is here

    def __init__(self, words):
        super().__init__()
        self.talked = []
        self.chosen = None
        self.pointed_at = None
        self.doing = None  # who he's with, or what he's playing on
        self.button = ViewButton(words, self)

    def box_of(self, name):
        """Where to click for this friend, or this thing to play on."""
        x, y = self.spots[name]
        _, wide, tall = SIZES[name]
        wide, tall = round(wide * self.size), round(tall * self.size)
        return QRect(round(x - wide / 2), round(y - tall), wide, tall + 2)

    def thing_at(self, event):
        """Friends come first, because they stand in front of things."""
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        if y >= TALL:
            return None
        for name in (*FRIENDS, *THINGS_TO_DO):
            if self.box_of(name).contains(int(x), int(y)):
                return name
        for name, box in self.other_boxes.items():
            if box.contains(int(x), int(y)):
                return name
        return None

    def mouseMoveEvent(self, event):
        self.pointed_at = self.thing_at(event)
        if self.pointed_at:
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        else:
            self.unsetCursor()
        self.update()
        event.ignore()

    def leaveEvent(self, event):
        self.pointed_at = None
        self.update()

    def mousePressEvent(self, event):
        thing = self.thing_at(event)
        if thing:
            self.picked.emit(thing)
        else:
            event.ignore()  # so that you can drag the window from here

    # --- Words on the picture ---

    def draw_fog(self, painter):
        """No fog out here. There's a sign."""

    def draw_tag(self, painter, x, y, *lines):
        """A small sign with its bottom at y. Each line has its words and a colour."""
        painter.setFont(TAG_FONT)
        letters = painter.fontMetrics()
        wide = max(letters.horizontalAdvance(words) for words, _ in lines) + 10
        tall = 12 * len(lines) + 4
        left = max(2, min(round(x * ZOOM - wide / 2), self.width() - wide - 2))
        top = max(2, round(y * ZOOM - tall))
        painter.fillRect(left, top, wide, tall, DARK)
        middle = Qt.AlignmentFlag.AlignCenter
        for number, (words, colour) in enumerate(lines):
            painter.setPen(colour)
            line = QRect(left, top + 2 + number * 12, wide, 12)
            painter.drawText(line, middle, words)

    def draw_friend_tag(self, painter, who, is_under=False):
        """The name, and what it knows about. Grey means you've had today's fact."""
        friend = FRIENDS[who]
        theme = (friend["theme"], QUIET if who in self.talked else YELLOW)
        box = self.box_of(who)
        y = box.bottom() + 15 if is_under else box.top()
        self.draw_tag(painter, box.center().x(), y, (friend["name"], CREAM), theme)

    def about(self, name):
        """The line at the bottom, for what you're pointing at."""
        if name in FRIENDS:
            friend = FRIENDS[name]
            words = f"{friend['name']}, {friend['has']}. Knows about {friend['theme']}"
            return words + (". You've talked today" if name in self.talked else "")
        if name in THINGS_TO_DO:
            return THINGS_TO_DO[name]["name"]
        return self.other_names.get(name, self.hint)

    def draw_labels(self, painter):
        top = DOWN * BIG
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        painter.setPen(CREAM if self.pointed_at else QUIET)
        strip = QRect(0, top, self.width(), LABELS)
        words = self.about(self.pointed_at or self.chosen)
        painter.drawText(strip, Qt.AlignmentFlag.AlignCenter, words)
