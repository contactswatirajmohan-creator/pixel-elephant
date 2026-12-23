"""What's behind the Moon: every big goal is a star sign, and he sits and looks at it.

You get here by clicking the Moon. He'd rather that you didn't. (He'd love it.)
"""

import random

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QFontMetrics, QImage, QPainter, QPixmap

from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    LABELS,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)

NIGHT = ["#14122b", "#191634", "#1f1b3e", "#262148", "#2d2753"]
FIRST, WIDE, TALL = 62, 53, 48  # where the star signs begin, and the room for each
IN_A_ROW = 4
UNLIT, JOINED, LIT_JOIN = QColor("#9a94c4"), QColor("#453f73"), QColor("#a08a4a")

# Each star sign is a list of stars, joined in this order. From the left, and the top
SIGNS = [
    [(6, 20), (12, 10), (20, 14), (28, 5), (36, 12), (44, 7)],
    [(10, 6), (18, 12), (14, 22), (26, 24), (34, 16), (42, 20)],
    [(8, 12), (18, 6), (28, 8), (34, 16), (28, 24), (16, 22)],
    [(6, 8), (14, 16), (22, 8), (30, 16), (38, 8), (44, 18)],
    [(24, 4), (30, 12), (40, 13), (32, 19), (34, 26), (22, 21)],
    [(8, 24), (12, 14), (22, 10), (32, 12), (40, 6), (42, 18)],
    [(10, 10), (10, 22), (22, 24), (24, 12), (34, 8), (44, 12)],
    [(6, 14), (16, 18), (26, 20), (36, 16), (42, 6), (30, 8)],
]


class Sky(Land):
    """The night from up there. Click a star sign to open that big goal."""

    picked_star = Signal(str)
    stands_at = 68

    def __init__(self):
        super().__init__()
        self.signs = []  # each big goal: its tag, its name, and how far it is
        self.now = None
        self.he_is_at = self.going_to = 12

    def show_signs(self, signs, now):
        self.signs = signs
        self.now = now
        self.background = self.draw_background()
        self.update()

    def corner_of(self, number):
        row, place = divmod(number, IN_A_ROW)
        return FIRST + place * WIDE, 2 + row * TALL

    def mousePressEvent(self, event):
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        for number, (tag, _, _) in enumerate(self.signs):
            if QRect(*self.corner_of(number), WIDE, TALL).contains(int(x), int(y)):
                self.picked_star.emit(tag)
                return
        event.ignore()

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        for number, colour in enumerate(NIGHT):
            painter.fillRect(0, number * 20, ACROSS, 20, QColor(colour))
        dice = random.Random(19)  # the same "random" stars every time
        for _ in range(110):
            spot = (dice.randrange(ACROSS), dice.randrange(DOWN))
            painter.fillRect(*spot, 1, 1, QColor("#5d568f"))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor("#f3ead2"))
        painter.drawEllipse(-20, 64, 84, 84)
        painter.setBrush(QColor("#d8cba9"))
        for crater in ((6, 82, 14, 7), (40, 74, 9, 4), (34, 90, 18, 8), (2, 95, 8, 4)):
            painter.drawEllipse(*crater)
        for number, (_, _, part) in enumerate(self.signs):
            self.draw_sign(painter, number, part)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_sign(self, painter, number, part):
        """The stars light up one by one, as you finish pieces of that goal."""
        left, top = self.corner_of(number)
        stars = [(left + x, top + y) for x, y in SIGNS[number % len(SIGNS)]]
        lit = int(part * len(stars))
        for place, (begin, end) in enumerate(zip(stars, stars[1:])):
            painter.setPen(LIT_JOIN if place + 1 < lit else JOINED)
            painter.drawLine(*begin, *end)
        for place, (x, y) in enumerate(stars):
            if place < lit:
                blocks(painter, YELLOW, (x - 1, y - 1, 3, 3), (x - 2, y, 5, 1))
                blocks(painter, YELLOW, (x, y - 2, 1, 5))
            else:
                blocks(painter, UNLIT, (x - 1, y, 3, 1), (x, y - 1, 1, 3))

    def draw_snow(self, painter):
        """No snow up here. The stars twinkle, one at a time."""
        if not self.signs:
            return
        number = self.beat // 3 % len(self.signs)
        left, top = self.corner_of(number)
        x, y = SIGNS[number % len(SIGNS)][self.beat % 6]
        blocks(painter, CREAM, (left + x, top + y, 1, 1))

    def draw_fog(self, painter):
        """There's no fog on the Moon."""

    def draw_labels(self, painter):
        painter.setFont(FONT)
        letters = QFontMetrics(FONT, self)
        for number, (tag, name, _) in enumerate(self.signs):
            left, top = self.corner_of(number)
            box = QRect(left * ZOOM, (top + 30) * ZOOM, WIDE * ZOOM - 6, 18)
            name = letters.elidedText(name, Qt.TextElideMode.ElideRight, box.width())
            painter.setPen(YELLOW if tag == self.now else CREAM)
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, name)
        strip = QRect(0, DOWN * ZOOM, self.width(), LABELS)
        painter.fillRect(strip, DARK)
        painter.setPen(CREAM)
        words = "The far side. Everything you're really after"
        if not self.signs:
            words = "Nothing up here yet. Add a big goal, and it gets a star sign"
        painter.drawText(strip, Qt.AlignmentFlag.AlignCenter, words)
