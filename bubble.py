from urllib.parse import quote

from PySide6.QtCore import QRect, Qt, QTimer, QUrl
from PySide6.QtGui import QDesktopServices, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

from mac_desktop import bring_to_front, send_to_desktop
from pixels import INK, LINK, PAPER, PIXEL, draw_paper, wrap_for

PADDING = 12
TEXT_WIDTH = 230
TAIL = 8  # the little pointer towards the elephant
LINK_WRAP = Qt.TextFlag.TextWordWrap

WIKIPEDIA = "https://en.wikipedia.org/w/index.php?search="


class Bubble(QWidget):
    """A silent speech bubble. Click it to close it, or to follow its link."""

    def __init__(self):
        super().__init__()
        self.text = ""
        self.look_up = None
        self.offer = None  # words to click, and what they do
        self.points_down = True
        self.tail_x = 0
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFont(QFont("Menlo", 11))

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.hide)

    def say(self, elephant, text, look_up=None, offer=None):
        self.text = text
        self.look_up = look_up
        self.offer = offer
        has_link = bool(look_up or offer)

        words = QFontMetrics(self.font())
        space = QRect(0, 0, TEXT_WIDTH, 1000)
        self.wrap = wrap_for(text, words, TEXT_WIDTH)
        self.text_box = words.boundingRect(space, self.wrap, text)
        self.link_box = QRect()
        if has_link:
            self.link_box = words.boundingRect(space, LINK_WRAP, self.link_text())
        gap = 8 if has_link else 0
        height = self.text_box.height() + gap + self.link_box.height()
        width = max(self.text_box.width(), self.link_box.width())
        self.setFixedSize(width + 2 * PADDING, height + 2 * PADDING + TAIL)

        self.stay_near(elephant)
        self.show()
        if elephant.in_front:
            bring_to_front(self)
        else:
            send_to_desktop(self)
        self.update()

        # Longer lines stay up longer, so there is time to read them
        reading_time = 3000 + 70 * len(text)
        self.timer.start(reading_time * 2 if has_link else reading_time)

    def link_text(self):
        if self.offer:
            return self.offer[0]
        return f"Look up: {self.look_up} >"

    def stay_near(self, elephant):
        """Sit above the elephant, or below it when there is no room above."""
        screen = elephant.screen().availableGeometry()
        middle = elephant.x() + elephant.width() // 2

        x = middle - self.width() // 2
        x = max(screen.left() + 4, min(x, screen.right() - self.width() - 4))

        y = elephant.y() - self.height() + 6
        self.points_down = y >= screen.top()
        if not self.points_down:
            y = elephant.y() + elephant.height()

        self.tail_x = max(12, min(middle - x, self.width() - 12))
        self.move(x, y)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        width = self.width()
        height = self.height() - TAIL
        top = 0 if self.points_down else TAIL

        draw_paper(painter, top, width, height)

        # The tail gets narrower as it nears the elephant
        for step in range(TAIL // PIXEL):
            half = TAIL - step * PIXEL
            if self.points_down:
                y = height - PIXEL + step * PIXEL
            else:
                y = TAIL - step * PIXEL
            painter.fillRect(self.tail_x - half, y, 2 * half, PIXEL, INK)
            painter.fillRect(
                self.tail_x - half + PIXEL, y, 2 * (half - PIXEL), PIXEL, PAPER
            )

        box = QRect(PADDING, top + PADDING, TEXT_WIDTH, self.text_box.height())
        painter.setPen(INK)
        painter.drawText(box, self.wrap, self.text)
        if self.look_up or self.offer:
            box = QRect(PADDING, box.bottom() + 9, TEXT_WIDTH, self.link_box.height())
            painter.setPen(LINK)
            painter.drawText(box, LINK_WRAP, self.link_text())

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            if self.look_up:
                QDesktopServices.openUrl(QUrl(WIKIPEDIA + quote(self.look_up)))
            self.hide()
            if self.offer:
                self.offer[1]()
