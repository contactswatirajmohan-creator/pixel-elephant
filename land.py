"""Draws the land on your map: the sky, the road, the places and the fog."""

import math
import random
from datetime import date

from PySide6.QtCore import QRect, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QFontMetrics, QImage, QPainter, QPixmap
from PySide6.QtWidgets import QWidget

import adventure
import dares
import diary
import habits
import light
import sun
from pixels import draw_door, draw_elephant, draw_thing

ZOOM = 3  # each pixel of the land is drawn 3 times bigger
ACROSS, DOWN = 276, 100
LABELS = 26  # the strip with the names of your goals

GROUND = 80  # where the road runs, counted from the top
START = 38  # where the road leaves the square
END = 272
PLACE = 34  # how wide a place is
HERO = 32  # how wide he is

TICK = 110  # milliseconds between pictures while he walks
SLOW_TICK = 400  # and while he stands still
STRIDE = 2
WALK = ["step 1", "stand", "step 2", "stand"]
SIGHT = 24  # how far the fog stays away from anything you have done
PUFF = 2  # the fog is drawn in blocks this big
FOG_DRIFTS = 10  # how many pictures before the fog moves a little

DARK = QColor("#262432")
YELLOW = QColor("#f6c844")
CREAM = QColor("#fdf8ec")
FONT = QFont("Menlo", 11)

# Doors hang in the sky, one for each small brave thing
DOOR_EVERY = 14  # how far apart they are
FIRST_DOOR = 46
DOORS_ACROSS = 13
DOOR_ROWS = [3, 18]

MOON = QRect(234, 4, 25, 25)  # where to click

# What he brought home from each trip stands along the road, oldest first
FIRST_THING = 48
THING_EVERY = 27
MOST_THINGS = 8
THING_CLEARS = 14  # a trip clears less fog than a step does

# A chessboard of numbers. It turns smooth fog into chunky pixels.
SPECKLE = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


class Land(QWidget):
    picked_goal = Signal(str)
    picked_moon = Signal()
    picked_thing = Signal(int)  # something he brought home, by its number
    arrived = Signal()  # he has walked to where he was going
    stride = STRIDE
    zoom = ZOOM
    stands_at = GROUND + 3  # where his feet are

    def __init__(self):
        super().__init__()
        self.setFixedSize(ACROSS * ZOOM, DOWN * ZOOM + LABELS)
        self.goals = []
        self.shows_names = True  # your goals have names on one page only
        self.setMouseTracking(True)
        self.chosen = None
        self.clues = 0
        self.doors = []  # the kind of each door you opened this month
        self.he_is_at = 6
        self.going_to = 6
        self.facing_left = False
        self.beat = 0  # counts pictures, so that everything moves together
        self.confetti = []
        self.things = []  # from his trips: number, souvenir, trip
        self.over_thing = None  # the one under the mouse
        self.background = QPixmap()
        self.fog = QPixmap()
        self.fog_was_for = None  # where he was when the fog was last drawn
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.next_picture)

    # --- What is on it ---

    def show_goals(self, goals, chosen, clues, doors=()):
        self.goals = goals
        self.chosen = chosen
        self.clues = clues
        self.doors = list(doors)[-DOORS_ACROSS * len(DOOR_ROWS) :]
        every = [(n, *one) for n, one in enumerate(adventure.shelf())]
        self.things = every[-MOST_THINGS:]
        self.stretch = (END - START) // max(1, len(goals))
        self.background = self.draw_background()
        self.fog_was_for = None
        self.update()

    def place_x(self, number):
        """The left side of this goal's place."""
        return START + (number + 1) * self.stretch - PLACE

    def stone_x(self, number, step):
        """Steps are stones, spread along the road to their goal."""
        begin = START + number * self.stretch
        room = self.stretch - PLACE
        count = len(self.goals[number]["steps"])
        return begin + round((step + 0.5) * room / count)

    def spot_of(self, tag):
        """Where he stands for this step or goal, or at the start of the road."""
        for number, goal in enumerate(self.goals):
            if goal["id"] == tag:
                return self.place_x(number) + (PLACE - HERO) // 2
            for place, step in enumerate(goal["steps"]):
                if step["id"] == tag:
                    return self.stone_x(number, place) - HERO // 2
        return 6

    def has_spot(self, tag):
        steps = [step["id"] for goal in self.goals for step in goal["steps"]]
        return tag in steps or tag in [goal["id"] for goal in self.goals]

    def put_him_at(self, tag):
        self.he_is_at = self.going_to = self.spot_of(tag)

    def walk_to(self, tag):
        self.going_to = self.spot_of(tag)
        self.timer.start(TICK)

    def is_walking(self):
        return self.he_is_at != self.going_to

    def celebrate(self):
        middle = (self.he_is_at + HERO / 2) * self.zoom
        for _ in range(60):
            colour = random.choice(["#f6c844", "#e8b0b8", "#fdf8ec", "#9fd3c7"])
            across, up = random.uniform(-9, 9), random.uniform(-22, -8)
            bit = [middle, (GROUND - 18) * ZOOM, across, up, QColor(colour)]
            self.confetti.append(bit)
        self.timer.start(TICK)

    # --- Moving ---

    def next_picture(self):
        self.beat += 1
        left = self.going_to - self.he_is_at
        if left:
            self.facing_left = left < 0
            step = min(self.stride, abs(left))
            self.he_is_at += -step if self.facing_left else step
        for bit in self.confetti:
            bit[0] += bit[2]
            bit[1] += bit[3]
            bit[3] += 3  # gravity: every moment, it falls a little faster
        self.confetti = [bit for bit in self.confetti if bit[1] < DOWN * ZOOM]
        if left and not self.is_walking():
            self.arrived.emit()
        self.timer.setInterval(TICK if self.is_busy() else SLOW_TICK)
        if self.can_be_seen():
            self.update()

    def is_busy(self):
        """Is something moving fast? Then draw more pictures."""
        return bool(self.is_walking() or self.confetti)

    def can_be_seen(self):
        """There is no point in drawing a map that is behind other windows."""
        window = self.window().windowHandle()
        return window is None or window.isExposed()

    def showEvent(self, event):
        self.timer.start(SLOW_TICK)

    def hideEvent(self, event):
        self.timer.stop()

    def leaveEvent(self, event):
        self.over_thing = None
        self.update()

    def trip_thing_at(self, event):
        """Which thing from a trip is under the mouse? None if there isn't one."""
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        if type(self) is not Land or not GROUND + 6 <= y < DOWN:
            return None
        for place in range(len(self.things)):
            if abs(x - thing_x(place)) <= THING_EVERY / 2 - 3:
                return place
        return None

    def is_on_moon(self, event):
        x, y = event.position().x() / ZOOM, event.position().y() / ZOOM
        return MOON.contains(int(x), int(y))

    def mouseMoveEvent(self, event):
        """Over something from a trip, the strip says what it is.

        For the moon, the only hint is that the mouse turns into a hand.
        """
        thing = self.trip_thing_at(event)
        if thing != self.over_thing:
            self.over_thing = thing
            self.update()
        if thing is not None or (type(self) is Land and self.is_on_moon(event)):
            self.setCursor(Qt.CursorShape.PointingHandCursor)
        else:
            self.unsetCursor()
        event.ignore()  # so that you can still drag the window from here

    def mousePressEvent(self, event):
        x = event.position().x() / ZOOM
        number = int(x - START) // self.stretch
        thing = self.trip_thing_at(event)
        if thing is not None:
            self.picked_thing.emit(self.things[thing][0])
        elif self.is_on_moon(event):
            self.picked_moon.emit()
        elif self.shows_names and x >= START and number < len(self.goals):
            self.picked_goal.emit(self.goals[number]["id"])
        else:
            event.ignore()  # not a goal, so you can drag the window from here

    # --- Drawing ---

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.drawPixmap(0, 0, self.background)
        painter.scale(self.zoom, self.zoom)
        self.draw_snow(painter)

        self.draw_him(painter)

        painter.resetTransform()
        self.draw_fog(painter)
        if type(self) is Land:
            self.draw_things(painter)
        for x, y, _, _, colour in self.confetti:
            painter.fillRect(int(x), int(y), 6, 6, colour)
        self.draw_labels(painter)

    def draw_things(self, painter):
        """From each trip, one thing on a small mat. The fog doesn't dare."""
        for place, (_, souvenir, _) in enumerate(self.things):
            rows = souvenir["picture"]
            wide, tall = 2 * max(len(row) for row in rows), 2 * len(rows)
            middle, bottom = thing_x(place) * ZOOM, DOWN * ZOOM - 4
            mat = YELLOW if place == self.over_thing else CREAM
            painter.fillRect(middle - 24, bottom - 4, 48, 6, DARK)
            painter.fillRect(middle - 22, bottom - 4, 44, 4, mat)
            painter.save()
            painter.translate(middle - wide // 2, bottom - 2 - tall)
            draw_thing(painter, rows, 2)
            painter.restore()

    def draw_him(self, painter):
        painter.save()
        painter.translate(self.he_is_at, self.stands_at - 30)
        frame = WALK[self.beat % len(WALK)] if self.is_walking() else self.resting()
        draw_elephant(painter, frame, 1, self.facing_left and self.is_walking())
        painter.restore()

    def resting(self):
        return "blink" if self.beat % 11 == 0 else "stand"

    def draw_background(self):
        """Everything that doesn't move, drawn once and kept."""
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        painter = QPainter(picture)
        colours = light.on_land()
        for number, colour in enumerate(colours["sky"]):
            painter.fillRect(0, number * 10, ACROSS, 11, QColor(colour))
        dice = random.Random(41)  # the same "random" stars every time
        for _ in range(70 if light.is_night() else 0):
            spot = (dice.randrange(ACROSS), dice.randrange(45))
            painter.fillRect(*spot, 1, 1, dice.choice([CREAM, QColor("#8f86b5")]))
        self.draw_moon(painter)
        self.draw_doors(painter)

        for x in range(ACROSS):
            far = 55 + round(6 * math.sin(x / 19) + 3 * math.sin(x / 7))
            near = 66 + round(4 * math.sin(x / 27 + 2) + 2 * math.sin(x / 9))
            painter.fillRect(x, far, 1, DOWN, QColor(colours["far hill"]))
            painter.fillRect(x, near, 1, DOWN, QColor(colours["hill"]))
        painter.fillRect(0, GROUND - 2, ACROSS, DOWN, QColor(colours["grass"]))
        for _ in range(90):
            tuft = (dice.randrange(ACROSS), dice.randrange(GROUND, DOWN))
            painter.fillRect(*tuft, 2, 1, QColor(colours["tuft"]))

        draw_square(painter)
        for number in range(len(self.goals)):
            painter.save()
            painter.translate(self.place_x(number), GROUND)
            PLACES[number % len(PLACES)](painter)
            painter.restore()

        painter.fillRect(0, GROUND + 1, ACROSS, 9, QColor(colours["road edge"]))
        painter.fillRect(0, GROUND + 2, ACROSS, 7, QColor(colours["road"]))
        self.draw_stones(painter)
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_moon(self, painter):
        """It turns a little with every clue. By day it's pale, but it's there."""
        colours = light.on_land()
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(colours["moon"]))
        painter.drawEllipse(236, 6, 21, 21)
        painter.setBrush(QColor(colours["moon spots"]))
        turn = min(self.clues, 12)
        painter.drawEllipse(235 + turn, 13, 5, 5)
        painter.drawEllipse(243 + turn // 2, 20, 3, 3)
        painter.drawEllipse(240 + turn, 9, 2, 2)

    def draw_doors(self, painter):
        for number, kind in enumerate(self.doors):
            x = FIRST_DOOR + number % DOORS_ACROSS * DOOR_EVERY
            bob = number * 5 % 4  # they don't quite line up
            painter.save()
            painter.translate(x, DOOR_ROWS[number // DOORS_ACROSS] + bob)
            draw_door(painter, dares.COLOURS[kind], True, 1)
            painter.restore()

    def draw_stones(self, painter):
        for number, goal in enumerate(self.goals):
            for place, step in enumerate(goal["steps"]):
                x = self.stone_x(number, place)
                painter.fillRect(x - 2, GROUND + 3, 4, 5, DARK)
                colour = YELLOW if step.get("done") else QColor("#b9adc0")
                painter.fillRect(x - 1, GROUND + 4, 2, 3, colour)
            if goal.get("done"):  # a flag on every place you have reached
                x = self.place_x(number) + PLACE - 3
                painter.fillRect(x, GROUND - 22, 1, 22, CREAM)
                painter.fillRect(x - 8, GROUND - 22, 8, 2, YELLOW)
                painter.fillRect(x - 8, GROUND - 20, 8, 2, DARK)
                painter.fillRect(x - 8, GROUND - 18, 8, 2, YELLOW)

    def draw_snow(self, painter):
        """It is always snowing at the Bureau of Days, the first place."""
        if not self.goals:
            return
        left = self.place_x(0)
        for flake in range(14):
            x = left + (flake * 11 + self.beat // 3) % PLACE
            y = 14 + (flake * 17 + self.beat) % (GROUND - 14)
            painter.fillRect(x, y, 1, 1, CREAM)

    def clear_spots(self):
        """Places the fog has left: where he is, and everything you have done."""
        spots = [16, self.he_is_at + HERO / 2]
        for number, goal in enumerate(self.goals):
            for place, step in enumerate(goal["steps"]):
                if step.get("done"):
                    spots.append(self.stone_x(number, place))
            if goal.get("done"):
                spots.append(self.place_x(number) + PLACE / 2)
        return spots

    def draw_fog(self, painter):
        """Fog takes the most work, so it is kept until he moves or it drifts."""
        now = (self.he_is_at, self.beat // FOG_DRIFTS, sun.sky_now())
        if now != self.fog_was_for:
            self.fog = self.make_fog()
            self.fog_was_for = now
        painter.drawPixmap(0, 0, self.fog)

    def make_fog(self):
        spots = self.clear_spots()
        fog = QColor(*light.on_land()["fog"])
        drift = self.beat // FOG_DRIFTS * FOG_DRIFTS / 40
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_ARGB32_Premultiplied)
        picture.fill(Qt.GlobalColor.transparent)
        painter = QPainter(picture)
        for column in range(0, ACROSS, PUFF):
            nearest = min(abs(column - spot) for spot in spots)
            thick = min(1, max(0, (nearest - SIGHT) / 18))
            for place in range(len(self.things)):
                away = abs(column - thing_x(place))
                thick = min(thick, max(0, (away - THING_CLEARS) / 8))
            if thick == 0:
                continue
            top = 34 + 7 * math.sin(column / 17 + drift) + 4 * math.sin(column / 6)
            for row in range(20, DOWN, PUFF):
                cloud = thick * min(1, max(0, (row - top) / 36)) * 16
                if cloud > SPECKLE[row // PUFF % 4][column // PUFF % 4]:
                    painter.fillRect(column, row, PUFF, PUFF, fog)
        painter.end()
        return QPixmap.fromImage(picture.scaled(ACROSS * ZOOM, DOWN * ZOOM))

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        strip = QRect(0, top, self.width(), LABELS)
        if self.over_thing is not None and self.over_thing < len(self.things):
            _, souvenir, trip = self.things[self.over_thing]
            painter.setPen(YELLOW)
            when = diary.in_short(trip["home"][:10])
            words = f"{when}, {souvenir['place']}: {souvenir['name']}"
            painter.drawText(strip, Qt.AlignmentFlag.AlignCenter, words)
            return
        if not self.shows_names:
            today = date.fromisoformat(habits.today())
            painter.setPen(CREAM)
            words = f"{today:%A} {today.day} {today:%B}"
            painter.drawText(strip, Qt.AlignmentFlag.AlignCenter, words)
            return
        letters = QFontMetrics(FONT, self)
        for number, goal in enumerate(self.goals):
            wide = self.stretch * ZOOM
            box = QRect(START * ZOOM + number * wide, top, wide, LABELS)
            painter.setPen(YELLOW if goal["id"] == self.chosen else CREAM)
            name = ("* " if goal.get("done") else "") + goal["name"]
            name = letters.elidedText(name, Qt.TextElideMode.ElideRight, wide - 12)
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, name)


def thing_x(place):
    """The middle of the mat for this thing."""
    return FIRST_THING + place * THING_EVERY


# --- The places. Each one stands on the ground: up is a minus number. ---


def blocks(painter, colour, *boxes):
    for box in boxes:
        painter.fillRect(*box, QColor(colour))


def draw_square(painter):
    """Where it starts: two poles, and where a wire might have been."""
    painter.save()
    painter.translate(0, GROUND)
    blocks(painter, "#51496f", (0, -26, 11, 26), (25, -30, 12, 30))
    blocks(painter, "#6b5f88", (0, -28, 12, 3), (24, -32, 14, 3))
    blocks(painter, "#f6c844", (3, -20, 3, 4), (29, -24, 3, 4), (29, -14, 3, 4))
    blocks(painter, "#262432", (3, -11, 3, 4))
    for x in range(12, 25, 3):  # only dots are left of it
        blocks(painter, "#b9adc0", (x, -44, 1, 1))
    blocks(painter, "#262432", (11, -46, 1, 46), (25, -46, 1, 46))
    painter.restore()


def draw_bureau(painter):
    """The Bureau of Days: nine flights of stairs, and no lift."""
    blocks(painter, "#5a5478", (8, -62, 18, 62), (4, -22, 26, 22))
    blocks(painter, "#443e60", (22, -62, 4, 62), (26, -22, 4, 22))
    blocks(painter, "#ecebf5", (6, -65, 22, 3), (10, -68, 14, 3), (3, -24, 28, 2))
    blocks(painter, "#fdf8ec", (13, -59, 8, 8))
    blocks(painter, "#262432", (16, -58, 1, 4), (16, -55, 3, 1))
    for floor in range(5):
        lit = "#f6c844" if floor in (0, 3) else "#2f2b4a"
        blocks(painter, lit, (11, -47 + floor * 7, 3, 4))
        blocks(painter, "#2f2b4a", (17, -47 + floor * 7, 3, 4))
    blocks(painter, "#262432", (14, -10, 6, 10))


def draw_library(painter):
    """The Library of Unfinished Things. The roof is a book, left open."""
    blocks(painter, "#7a5a5f", (3, -30, 28, 30))
    blocks(painter, "#5f454d", (27, -30, 4, 30))
    for step in range(5):
        blocks(painter, "#fdf8ec", (step, -34 - step, 17 - step, 2))
        blocks(painter, "#e4d9c0", (17, -34 - step, 17 - step, 2))
    blocks(painter, "#a8424a", (0, -32, 34, 2))
    for x in (5, 12, 19, 25):
        blocks(painter, "#d9c7b0", (x, -28, 3, 26))
    blocks(painter, "#f6c844", (9, -22, 2, 6), (16, -22, 2, 6))
    blocks(painter, "#4e8a86", (1, -4, 9, 2))
    blocks(painter, "#f6c844", (2, -6, 7, 2))
    blocks(painter, "#a8424a", (1, -8, 8, 2))


def draw_station(painter):
    """The Drowned Station: trains still arrive, and nobody gets off."""
    blocks(painter, "#2f6f86", (0, -40, 34, 40))
    blocks(painter, "#4fa3ae", (0, -42, 34, 2), (5, -44, 7, 2), (20, -44, 8, 2))
    blocks(painter, "#23495f", (4, -28, 26, 28), (8, -32, 18, 4))
    blocks(painter, "#12293a", (8, -20, 18, 20), (11, -23, 12, 3))
    blocks(painter, "#fdf8ec", (14, -31, 6, 6))
    blocks(painter, "#262432", (17, -30, 1, 3))
    blocks(painter, "#a8424a", (10, -13, 14, 11))
    blocks(painter, "#f6c844", (12, -11, 4, 4), (18, -11, 4, 4))
    blocks(painter, "#e8b0b8", (2, -36, 4, 2), (6, -37, 1, 4))
    blocks(painter, "#a9e0e0", (30, -20, 1, 1), (31, -26, 1, 1), (29, -34, 2, 2))


def draw_hotel(painter):
    """The Hotel Pell: forty rooms, forty-one keys."""
    blocks(painter, "#8a6f94", (4, -36, 26, 36), (12, -46, 10, 10))
    blocks(painter, "#6d5678", (26, -36, 4, 36), (19, -46, 3, 10))
    blocks(painter, "#40355a", (2, -39, 30, 3), (10, -49, 14, 3), (14, -53, 6, 4))
    for x in (7, 14, 21):
        blocks(painter, "#2f2b4a", (x, -32, 4, 6), (x, -22, 4, 6))
    blocks(painter, "#d9f0ea", (15, -44, 4, 6))  # she is quite sure she's alive
    blocks(painter, "#262432", (16, -42, 1, 1), (18, -42, 1, 1))
    blocks(painter, "#f6c844", (21, -22, 4, 6), (12, -14, 10, 2))
    blocks(painter, "#262432", (14, -11, 6, 11))


PLACES = [draw_bureau, draw_library, draw_station, draw_hotel]
