"""Fireworks over his head when you finish something. You can click through them."""

import math
import random

from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QWidget

from mac_desktop import bring_to_front

WIDE, TALL = 340, 300
TICK = 40  # milliseconds between pictures
CHUNK = 4  # how big a spark is
RISE = 9  # how fast a rocket climbs
SPARKS = 28  # in every bang
LIFE = 24  # how many pictures a spark lasts
FLICKERS = 9  # near the end, it goes on and off
APART = 7  # pictures between one rocket and the next
COLOURS = ["#f6c844", "#e8707a", "#9fd3c7", "#c79af0", "#fdf8ec", "#f0884a"]


class Fireworks(QWidget):
    def __init__(self):
        super().__init__()
        self.rockets = []
        self.sparks = []
        flags = Qt.WindowType.FramelessWindowHint
        self.setWindowFlags(flags | Qt.WindowType.WindowTransparentForInput)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setFixedSize(WIDE, TALL)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_picture)

    def go_off(self, elephant, how_many):
        """One for a task, and a whole show for a finished day."""
        screen = elephant.screen().availableGeometry()
        x = elephant.x() + (elephant.width() - WIDE) // 2
        y = elephant.y() + elephant.height() // 2 - TALL
        x = max(screen.left(), min(x, screen.right() - WIDE))
        self.move(x, max(screen.top(), y))
        start = elephant.x() + elephant.width() // 2 - self.x()
        for number in range(how_many):
            rocket = {
                "wait": number * APART,
                "x": start,
                "y": TALL - 20,
                "sideways": random.uniform(-4, 4) if number else 0,
                "bang": random.randint(60, 130),  # how high up, counted from the top
                "colour": QColor(random.choice(COLOURS)),
            }
            self.rockets.append(rocket)
        self.show()
        bring_to_front(self)
        self.timer.start(TICK)

    def next_picture(self):
        for rocket in list(self.rockets):
            if rocket["wait"] > 0:
                rocket["wait"] -= 1
                continue
            rocket["y"] -= RISE
            rocket["x"] += rocket["sideways"]
            if rocket["y"] <= rocket["bang"]:
                self.rockets.remove(rocket)
                self.burst(rocket)
        for spark in self.sparks:
            spark["x"] += spark["across"]
            spark["y"] += spark["down"]
            spark["down"] += 0.18  # gravity: every moment, it falls a little faster
            spark["life"] -= 1
        self.sparks = [spark for spark in self.sparks if spark["life"] > 0]
        if not self.rockets and not self.sparks:
            self.timer.stop()
            self.hide()
        self.update()

    def burst(self, rocket):
        for number in range(SPARKS):
            way = number * 2 * math.pi / SPARKS
            speed = random.uniform(2.2, 4.2)
            spark = {
                "x": rocket["x"],
                "y": rocket["y"],
                "across": speed * math.cos(way),
                "down": speed * math.sin(way) - 1,
                "life": LIFE - random.randrange(6),
                "colour": rocket["colour"] if number % 4 else QColor("#fdf8ec"),
            }
            self.sparks.append(spark)

    def paintEvent(self, event):
        painter = QPainter(self)
        for rocket in self.rockets:
            if rocket["wait"] <= 0:
                self.dot(painter, rocket["x"], rocket["y"], rocket["colour"])
                self.dot(painter, rocket["x"], rocket["y"] + 8, QColor("#fdf8ec"))
        for spark in self.sparks:
            if spark["life"] > FLICKERS or spark["life"] % 2:
                self.dot(painter, spark["x"], spark["y"], spark["colour"])

    def dot(self, painter, x, y, colour):
        """Every spark sits on a grid, so that it looks as chunky as he does."""
        spot = (int(x) // CHUNK * CHUNK, int(y) // CHUNK * CHUNK)
        painter.fillRect(*spot, CHUNK, CHUNK, colour)
