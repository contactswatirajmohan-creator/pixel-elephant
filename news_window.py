"""The morning paper: ten headlines on one page, and then it stops."""

from datetime import date

from PySide6.QtCore import QRect, Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import gossip
import habits
import news
from deck import Deck
from habit_list import HOVER
from lines import NEWS
from mac_desktop import app_in_use, give_back_focus, invite_typing
from meeting import STYLE
from pixels import INK, LINK, draw_paper, wrap_for

MARGIN = 18
COLUMN = 380  # how wide each of the two columns is
BETWEEN = 16
LENGTHS = (news.LONGEST, 130, 80, 40)  # letters in a summary, longest first
NUMBER = 28  # room for the number beside each headline
HEADLINE = QFont("Menlo", 12, QFont.Weight.Bold)
SUMMARY = QFont("Menlo", 11)
OPENER = QFont("Menlo", 11)
OPENER.setItalic(True)  # his words lean over, and the BBC's stand up straight


def glued(words):
    """Keep these words together on one line."""
    return words.replace(" ", "\N{NO-BREAK SPACE}")


class Story(QWidget):
    """His opener, then the BBC's own headline and summary. Click to read it all."""

    def __init__(self, number, story, opener, ending):
        super().__init__()
        self.number = number
        self.story = {**story, "opener": opener}
        self.story["summary"] = f"{story['summary']} {glued(ending)}".strip()
        self.hovering = False
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        room = QRect(NUMBER, 8, COLUMN - NUMBER - 8, 1000)
        self.opener_wrap, self.opener_box = self.measure(OPENER, "opener", room)
        room.moveTop(self.opener_box.bottom() + 3)
        self.headline_wrap, self.headline_box = self.measure(HEADLINE, "headline", room)
        room.moveTop(self.headline_box.bottom() + 4)
        self.summary_wrap, self.summary_box = self.measure(SUMMARY, "summary", room)
        self.setFixedSize(COLUMN, self.summary_box.bottom() + 9)

    def measure(self, font, part, room):
        """How the words wrap, and how much space they take."""
        letters = QFontMetrics(font, self)
        wrap = wrap_for(self.story[part], letters, room.width())
        height = letters.boundingRect(room, wrap, self.story[part]).height()
        return wrap, QRect(room.x(), room.y(), room.width(), height)

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.hovering:
            painter.fillRect(self.rect(), HOVER)
        painter.setFont(HEADLINE)
        painter.setPen(LINK)
        spot = QRect(0, self.headline_box.y(), NUMBER - 6, 20)
        painter.drawText(spot, Qt.AlignmentFlag.AlignRight, str(self.number))
        painter.setFont(OPENER)
        painter.drawText(self.opener_box, self.opener_wrap, self.story["opener"])
        painter.setFont(HEADLINE)
        painter.setPen(LINK if self.hovering else INK)
        painter.drawText(self.headline_box, self.headline_wrap, self.story["headline"])
        painter.setFont(SUMMARY)
        painter.setPen(INK)
        painter.drawText(self.summary_box, self.summary_wrap, self.story["summary"])

    def enterEvent(self, event):
        self.hovering = True
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            QDesktopServices.openUrl(QUrl(self.story["link"]))


class NewsWindow(QWidget):
    asked_for_map = Signal()
    asked_for_list = Signal()
    asked_again = Signal()  # the news didn't come, and you want to try once more

    def __init__(self):
        super().__init__()
        self.grab_point = None
        self.lines = {when: Deck(lines) for when, lines in NEWS.items()}
        self.setWindowTitle("Today's news")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet(STYLE)

        self.title = QLabel()
        self.words = QLabel()
        self.words.setWordWrap(True)
        close = QPushButton("Close")
        close.clicked.connect(self.close)
        top = QHBoxLayout()
        top.addWidget(self.title)
        top.addSpacing(14)
        top.addWidget(self.words, 1)
        for words, asked in (
            ("Your map", self.asked_for_map),
            ("Today's list", self.asked_for_list),
        ):
            button = QPushButton(words)
            button.setObjectName("tab")
            button.clicked.connect(lambda _, asked=asked: self.leave_for(asked))
            top.addWidget(button)
            top.addSpacing(6)
        top.addWidget(close)

        self.page = QWidget()
        columns = QHBoxLayout(self.page)
        columns.setContentsMargins(0, 0, 0, 0)
        columns.setSpacing(BETWEEN)
        self.columns = [QVBoxLayout(), QVBoxLayout()]
        for column in self.columns:
            column.setSpacing(0)
            columns.addLayout(column)

        self.again = QPushButton("Try again")
        self.again.setObjectName("next")  # the yellow one
        self.again.clicked.connect(self.asked_again)
        self.credit = QPushButton(f"World news from {news.SOURCE} >")
        self.credit.setStyleSheet("color: #a06a00;")
        self.credit.clicked.connect(lambda: QDesktopServices.openUrl(QUrl(news.HOME)))

        everything = QVBoxLayout(self)
        everything.setContentsMargins(MARGIN, 10, MARGIN, 14)
        everything.setSpacing(8)
        everything.addLayout(top)
        everything.addWidget(self.page)
        everything.addWidget(self.again, alignment=Qt.AlignmentFlag.AlignLeft)
        everything.addWidget(self.credit, alignment=Qt.AlignmentFlag.AlignLeft)
        self.setFixedWidth(2 * COLUMN + BETWEEN + 2 * MARGIN)

    def appear(self, is_fetching):
        self.fill(is_fetching)
        self.show()
        self.to_the_middle()
        invite_typing(self)
        self.activateWindow()

    def leave_for(self, asked):
        self.close()
        asked.emit()

    def fill(self, is_fetching=False):
        """Put today's stories on the page. Trim the summaries if it gets too tall."""
        room = self.screen().availableGeometry().height()
        for longest in LENGTHS:
            self.put_stories(is_fetching, longest)
            if self.height() <= room:
                return

    def put_stories(self, is_fetching, longest):
        """Five in each column."""
        for column in self.columns:
            while column.count():
                old = column.takeAt(0).widget()
                if old is not None:
                    old.hide()
                    old.deleteLater()
        stories = [
            {**story, "summary": news.shorten(story["summary"], longest)}
            for story in news.todays()
        ]
        half = (len(stories) + 1) // 2
        told = gossip.tell(stories, habits.today())
        for number, story in enumerate(stories, start=1):
            column = self.columns[0] if number <= half else self.columns[1]
            row = Story(number, story, *told[number - 1])
            column.addWidget(row)
            row.show()
        for column in self.columns:
            column.addStretch()

        today = date.fromisoformat(habits.today())
        self.title.setText(f"THE NEWS, {today.day} {today.strftime('%B').upper()}")
        when = "here" if stories else "fetching" if is_fetching else "nothing"
        self.words.setText(self.lines[when].draw())
        self.page.setVisible(bool(stories))
        self.credit.setVisible(bool(stories))
        self.again.setVisible(when == "nothing")
        self.page.layout().activate()  # the page first, because the window goes by it
        self.layout().invalidate()
        self.layout().activate()
        self.setFixedHeight(self.layout().totalHeightForWidth(self.width()))
        self.update()

    def to_the_middle(self):
        screen = self.screen().availableGeometry()
        self.move(screen.center() - self.rect().center())

    # --- The window itself ---

    def closeEvent(self, event):
        give_back_focus(app_in_use())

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
