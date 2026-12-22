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

# Walking
WALK = ["stand", "step 2", "stand", "step 1"]  # counted down, so it ends on "stand"
WALK_HOLD = 140  # milliseconds between steps
STRIDE = 3  # how far each step moves it across the screen
PATCH = 150  # how far it will wander from where you put it

RIGHT = 1
LEFT = -1


class Elephant(QWidget):
    def __init__(self):
        super().__init__()
        self.frame = "stand"
        self.facing = RIGHT
        self.steps_left = 0
        self.home_x = None  # the middle of its patch
        self.grab_point = None
        self.setFixedSize(GRID * SCALE, GRID * SCALE)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.next_frame)
        self.timer.start(HOLD[self.frame])

    # --- What it does next ---

    def next_frame(self):
        if self.steps_left > 0:
            self.take_step()
        else:
            self.rest()
        self.update()

        if self.steps_left > 0:
            self.timer.start(WALK_HOLD)
        else:
            self.timer.start(HOLD[self.frame])

    def rest(self):
        if self.frame != "stand":
            self.frame = "stand"
            return

        # Usually breathe, sometimes blink, now and then flick an ear or stroll
        choices = ["breathe", "blink", "ear", "stroll"]
        choice = random.choices(choices, weights=[6, 3, 1, 1])[0]
        if choice != "stroll":
            self.frame = choice
        elif self.grab_point is None:  # no walking while you are holding it
            self.start_stroll()

    def start_stroll(self):
        if self.home_x is None:
            self.home_x = self.x()
        self.facing = random.choice([LEFT, RIGHT])
        self.steps_left = random.randint(4, 10) * len(WALK)

    def take_step(self):
        screen = self.screen().availableGeometry()
        furthest_left = max(self.home_x - PATCH, screen.left())
        furthest_right = min(self.home_x + PATCH, screen.right() - self.width())

        # Turn around at the edge of its patch or the screen
        next_x = self.x() + STRIDE * self.facing
        if next_x < furthest_left:
            self.facing = RIGHT
        elif next_x > furthest_right:
            self.facing = LEFT

        self.move(self.x() + STRIDE * self.facing, self.y())
        self.steps_left -= 1
        self.frame = WALK[self.steps_left % len(WALK)]

    # --- How it looks ---

    def paintEvent(self, event):
        painter = QPainter(self)
        for y, row in enumerate(FRAMES[self.frame]):
            if self.facing == LEFT:
                row = row[::-1]  # read the row backwards: a mirror image
            for x, letter in enumerate(row):
                if letter != ".":
                    colour = QColor(COLOURS[letter])
                    painter.fillRect(x * SCALE, y * SCALE, SCALE, SCALE, colour)

    # --- When you touch it ---

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.grab_point = event.position().toPoint()
            self.steps_left = 0
            self.frame = "stand"
            self.update()
        if event.button() == Qt.MouseButton.RightButton:
            QApplication.quit()

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        self.grab_point = None
        self.home_x = self.x()  # wherever you put it is its new patch


if __name__ == "__main__":
    app = QApplication([])
    elephant = Elephant()
    elephant.show()
    send_to_desktop(elephant)
    app.exec()
