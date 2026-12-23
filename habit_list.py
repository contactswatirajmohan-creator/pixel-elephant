"""The little list of habits that opens beside the elephant."""

from PySide6.QtCore import QRect, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QVBoxLayout, QWidget

from mac_desktop import bring_to_front
from pixels import INK, LINK, PIXEL, draw_paper, wrap_for

WIDTH = 270
MARGIN = 14
GAP = 8  # between the list and the elephant
STAYS_OPEN = 60_000  # closes itself after a minute without you (1000 is one second)

TICKED = QColor("#f6c844")
HOVER = QColor("#f6ecd0")
FONT = QFont("Menlo", 12)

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


class Row(QWidget):
    """One line of the list. Click anywhere on it."""

    clicked = Signal(str)

    def __init__(self, text, ticked=None):
        super().__init__()
        self.text = text
        self.ticked = ticked  # None means there is no box to tick
        self.hovering = False
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        self.left = 6 if ticked is None else BOX + 16
        space = QRect(0, 0, WIDTH - 2 * MARGIN - self.left - 4, 1000)
        letters = QFontMetrics(FONT, self)
        self.wrap = wrap_for(text, letters, space.width())
        words = letters.boundingRect(space, self.wrap, text)
        self.words = QRect(self.left, 6, space.width(), words.height())
        self.setFixedSize(WIDTH - 2 * MARGIN, max(BOX, words.height()) + 12)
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

        top = (self.height() - BOX) // 2
        painter.fillRect(4, top, BOX, BOX, INK)
        inside = TICKED if self.ticked else QColor("#ffffff")
        painter.fillRect(
            4 + PIXEL, top + PIXEL, BOX - 2 * PIXEL, BOX - 2 * PIXEL, inside
        )
        if self.ticked:
            for y, line in enumerate(TICK):
                for x, letter in enumerate(line):
                    if letter == "x":
                        painter.fillRect(
                            4 + (x + 2) * PIXEL,
                            top + (y + 2) * PIXEL,
                            PIXEL,
                            PIXEL,
                            INK,
                        )

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.clicked.emit(self.text)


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
    closed = Signal()

    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.rows = QVBoxLayout(self)
        self.rows.setContentsMargins(MARGIN, MARGIN, MARGIN, MARGIN - 4)
        self.rows.setSpacing(0)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.close_if_forgotten)

    def fill(self, words, habits, done):
        """Write the whole list again."""
        while self.rows.count():
            old = self.rows.takeAt(0).widget()
            old.hide()
            old.deleteLater()

        self.rows.addWidget(Words(words))
        for habit in habits:
            row = Row(habit, ticked=habit in done)
            row.clicked.connect(self.picked)
            self.rows.addWidget(row)
        if not habits:
            row = Row("Choose some habits >")
            row.clicked.connect(lambda _: self.asked_for_habits.emit())
            self.rows.addWidget(row)
        close = Row("Close")
        close.clicked.connect(lambda _: self.close())
        self.rows.addWidget(close)

        height = 2 * MARGIN - 4
        for place in range(self.rows.count()):
            row = self.rows.itemAt(place).widget()
            row.show()
            height += row.height()
        self.setFixedSize(WIDTH, height)
        self.update()
        self.timer.start(STAYS_OPEN)

    def open_beside(self, elephant):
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
