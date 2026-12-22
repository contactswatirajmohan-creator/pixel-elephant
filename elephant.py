import random

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QApplication, QWidget

from elephant_art import COLOURS, FRAMES
from mac_desktop import send_to_desktop

GRID = 32  # the drawing is 32 pixels wide and tall
SCALE = 2  # each pixel is drawn 2 times bigger

# How long each drawing stays up, in milliseconds (1000 = one second)
HOLD = {"stand": 900, "breathe": 900, "blink": 150, "ear": 250}


class Elephant(QWidget):
    def __init__(self):
        super().__init__()
        self.frame = "stand"
        self.grab_point = None
        self.setFixedSize(GRID * SCALE, GRID * SCALE)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.next_frame)
        self.timer.start(HOLD[self.frame])

    def next_frame(self):
        if self.frame == "stand":
            # Usually breathe, sometimes blink, now and then flick an ear
            choices = ["breathe", "blink", "ear"]
            self.frame = random.choices(choices, weights=[6, 3, 1])[0]
        else:
            self.frame = "stand"
        self.update()
        self.timer.start(HOLD[self.frame])

    def paintEvent(self, event):
        painter = QPainter(self)
        for y, row in enumerate(FRAMES[self.frame]):
            for x, letter in enumerate(row):
                if letter != ".":
                    colour = QColor(COLOURS[letter])
                    painter.fillRect(x * SCALE, y * SCALE, SCALE, SCALE, colour)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.grab_point = event.position().toPoint()
        if event.button() == Qt.MouseButton.RightButton:
            QApplication.quit()

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        self.grab_point = None


if __name__ == "__main__":
    app = QApplication([])
    elephant = Elephant()
    elephant.show()
    send_to_desktop(elephant)
    app.exec()
