import random

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QApplication, QMenu, QWidget

from bubble import Bubble
from deck import Deck
from elephant_art import COLOURS, FRAMES
from lines import BOOKS, FACTS, LINES
from mac_desktop import send_to_desktop

GRID = 32  # the drawing is 32 pixels wide and tall
SCALE = 2  # each pixel is drawn 2 times bigger

# How long each drawing stays up, in milliseconds (1000 = one second)
HOLD = {
    "stand": 900,
    "breathe": 900,
    "blink": 150,
    "ear": 250,
    "sit": 900,
    "sit breathe": 900,
    "sit blink": 150,
    "nap 1": 1400,
    "nap 2": 1400,
    "carried 1": 200,
    "carried 2": 200,
}

# The main picture for each mood
MAIN_PICTURE = {
    "standing": "stand",
    "sitting": "sit",
    "napping": "nap 1",
    "carried": "carried 1",
}

# The little movements in each mood. A bigger number means more often.
FIDGETS = {
    "standing": {"breathe": 6, "blink": 3, "ear": 1},
    "sitting": {"sit breathe": 6, "sit blink": 2},
    "napping": {"nap 2": 1},
    "carried": {"carried 2": 1},
}

# How many fidgets before it changes mood: at least, at most
PATIENCE = {"standing": (3, 8), "sitting": (5, 12), "napping": (8, 16)}

# Which moods can follow each mood. A bigger number means more likely.
NEXT_MOODS = {
    "standing": {"walking": 3, "sitting": 1},
    "walking": {"standing": 1},
    "sitting": {"standing": 2, "napping": 1},
    "napping": {"sitting": 1},
}

# Walking
WALK = ["stand", "step 2", "stand", "step 1"]  # counted down, so it ends on "stand"
WALK_HOLD = 140  # milliseconds between steps
STRIDE = 3  # how far each step moves it across the screen
PATCH = 150  # how far it will wander from where you put it

# Talking
MINUTE = 60 * 1000
REMARK_GAP = (8, 12)  # minutes between remarks: at least, at most
FIRST_FACT = 15  # minutes before the first fact
FACT_GAP = 120  # minutes between facts
BOOK_EVERY = 4  # every fourth fact is a book

RIGHT = 1
LEFT = -1


def pick(options):
    """Choose one at random. Bigger numbers are chosen more often."""
    return random.choices(list(options), weights=options.values())[0]


class Elephant(QWidget):
    def __init__(self):
        super().__init__()
        self.facing = RIGHT
        self.steps_left = 0
        self.home_x = None  # the middle of its patch
        self.grab_point = None
        self.setFixedSize(GRID * SCALE, GRID * SCALE)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.next_picture)
        self.change_mood("standing")

        # A joke book with one shuffled pile for each kind of moment
        self.lines = {moment: Deck(lines) for moment, lines in LINES.items()}
        self.facts = Deck(FACTS)
        self.books = Deck(BOOKS)
        self.facts_told = 0
        self.last_words = None
        self.bubble = Bubble()

        self.remark_timer = QTimer(self)
        self.remark_timer.setSingleShot(True)
        self.remark_timer.timeout.connect(self.make_remark)
        self.remark_timer.start(random.randint(*REMARK_GAP) * MINUTE)

        self.fact_timer = QTimer(self)
        self.fact_timer.setSingleShot(True)
        self.fact_timer.timeout.connect(self.share_fact)
        self.fact_timer.start(FIRST_FACT * MINUTE)

    # --- What it does next ---

    def change_mood(self, mood):
        self.mood = mood
        if mood == "walking":
            self.start_stroll()
        else:
            self.frame = MAIN_PICTURE[mood]
            self.timer.start(HOLD[self.frame])
        if mood in PATIENCE:
            self.fidgets_left = random.randint(*PATIENCE[mood])
        if mood in ("sitting", "napping"):
            self.facing = RIGHT  # keeps the "z" the right way round
        self.update()

    def next_picture(self):
        if self.mood == "walking":
            self.take_step()
        elif self.frame != MAIN_PICTURE[self.mood]:
            self.show_picture(MAIN_PICTURE[self.mood])
        elif self.mood == "carried" or self.fidgets_left > 0:
            self.fidget()
        else:
            self.change_mood(pick(NEXT_MOODS[self.mood]))

    def show_picture(self, name):
        self.frame = name
        self.update()
        self.timer.start(HOLD[name])

    def fidget(self):
        self.fidgets_left -= 1
        self.show_picture(pick(FIDGETS[self.mood]))

    # --- Walking ---

    def start_stroll(self):
        if self.home_x is None:
            self.home_x = self.x()
        self.facing = random.choice([LEFT, RIGHT])
        self.steps_left = random.randint(4, 10) * len(WALK)
        self.timer.start(WALK_HOLD)

    def take_step(self):
        if self.steps_left == 0:
            self.change_mood(pick(NEXT_MOODS["walking"]))
            return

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
        self.update()
        self.timer.start(WALK_HOLD)

    # --- Talking ---

    def say(self, text, look_up=None):
        self.last_words = (text, look_up)
        self.bubble.say(self, text, look_up)

    def busy(self):
        return self.mood in ("napping", "carried") or self.bubble.isVisible()

    def make_remark(self):
        if self.busy():
            self.remark_timer.start(MINUTE)  # try again in a minute
            return
        moment = self.mood if self.mood in self.lines else "thinking"
        self.say(self.lines[moment].draw())
        self.remark_timer.start(random.randint(*REMARK_GAP) * MINUTE)

    def share_fact(self):
        if self.busy():
            self.fact_timer.start(MINUTE)
            return
        self.tell_me_something()

    def tell_me_something(self):
        self.facts_told += 1
        deck = self.books if self.facts_told % BOOK_EVERY == 0 else self.facts
        card = deck.draw()
        self.say(card["text"], card["look up"])
        self.fact_timer.start(FACT_GAP * MINUTE)

    def say_that_again(self):
        self.say(*self.last_words)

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
            moment = "woken up" if self.mood == "napping" else "picked up"
            self.change_mood("carried")
            self.say(self.lines[moment].draw())

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.grab_point = None
            self.home_x = self.x()  # wherever you put it is its new patch
            self.change_mood("standing")
            if not self.bubble.isVisible():  # let it finish its last sentence
                self.say(self.lines["put down"].draw())

    def moveEvent(self, event):
        if self.bubble.isVisible():
            self.bubble.stay_near(self)

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        menu.addAction("Tell me something", self.tell_me_something)
        if self.last_words:
            menu.addAction("Say that again", self.say_that_again)
        menu.addSeparator()
        menu.addAction("Close", QApplication.quit)
        menu.exec(event.globalPos())


if __name__ == "__main__":
    app = QApplication([])
    elephant = Elephant()
    elephant.show()
    send_to_desktop(elephant)
    app.exec()
