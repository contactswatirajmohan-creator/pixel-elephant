"""Draws a week as a road with seven days on it. He walks to the one you click."""

from datetime import date

from PySide6.QtCore import QRect, Qt, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPixmap

import habits
import light
import sun
from land import (
    ACROSS,
    CREAM,
    DARK,
    DOWN,
    FONT,
    GROUND,
    HERO,
    LABELS,
    YELLOW,
    ZOOM,
    Land,
    blocks,
)
from month_art import TALL, WIDE
from month_sets import draw_picture

DAY = 39  # how wide one day is
EDGE = (ACROSS - 7 * DAY) // 2
PARCEL = 5  # a task is a small parcel in front of its day
MOST_PARCELS = 6

# The sky over a day that's behind you, over today, and over one still to come
BEHIND = {
    sun.DAY: ["#a9b9c4", "#b4c2ca", "#c0ccd0", "#cdd6d6", "#dadfdb"],
    sun.GLOW: ["#6a5f82", "#7a6a8a", "#8c7692", "#9f8399", "#b2919f"],
    sun.NIGHT: ["#322c55", "#3c3462", "#4a3f70", "#5b4c7e", "#6d5a8a"],
}
TODAY = {
    sun.DAY: ["#7db4d8", "#93c4e0", "#abd3e6", "#c6e1ea", "#e2eeea"],
    sun.GLOW: ["#8f709a", "#b5829a", "#d99a93", "#f0b78f", "#f9d3a0"],
    sun.NIGHT: ["#1d1b3a", "#2a2750", "#3c3768", "#544b82", "#6f639a"],
}
AHEAD = {
    sun.DAY: ["#cfe3e6", "#d8e8e7", "#e1ede8", "#eaf1e8", "#f2f5e9"],
    sun.GLOW: ["#c9a9ad", "#d6b5af", "#e2c2b2", "#ecd0b8", "#f5dfc2"],
    sun.NIGHT: ["#6b6592", "#7f739c", "#977fa4", "#b08fa9", "#c8a2ae"],
}


class Days(Land):
    """Like the land, but every place on it is a day."""

    picked_day = Signal(str)
    stride = 5

    def __init__(self):
        super().__init__()
        self.days = []
        self.day = None

    def show_days(self, days, day):
        """Seven days with their tasks. In another week, he walks in from the side."""
        old = self.days[0]["day"] if self.days else None
        self.days, self.day = days, day
        if self.isHidden() or old is None:
            self.put_him_at(day)
        elif days[0]["day"] != old:
            self.he_is_at = -HERO if days[0]["day"] > old else ACROSS
        self.background = self.draw_background()
        if self.going_to != self.spot_of(day) or self.is_walking():
            self.walk_to(day)
        self.update()

    def spot_of(self, day):
        names = [one["day"] for one in self.days]
        place = names.index(day) if day in names else 0
        return EDGE + place * DAY + (DAY - HERO) // 2

    def mousePressEvent(self, event):
        place = int(event.position().x() / ZOOM - EDGE) // DAY
        if 0 <= place < len(self.days):
            self.picked_day.emit(self.days[place]["day"])

    # --- Drawing ---

    def draw_background(self):
        picture = QImage(ACROSS, DOWN, QImage.Format.Format_RGB32)
        picture.fill(QColor(BEHIND[sun.sky_now()][0]))
        colours = light.on_land()
        painter = QPainter(picture)
        for place, day in enumerate(self.days):
            painter.save()
            painter.translate(EDGE + place * DAY, 0)
            draw_sky(painter, day["day"])
            painter.restore()
        painter.fillRect(0, GROUND - 2, ACROSS, DOWN, QColor(colours["grass"]))
        painter.fillRect(0, GROUND + 1, ACROSS, 9, QColor(colours["road edge"]))
        painter.fillRect(0, GROUND + 2, ACROSS, 7, QColor(colours["road"]))
        for place, day in enumerate(self.days):
            painter.save()
            painter.translate(EDGE + place * DAY, 0)
            draw_what_it_holds(painter, day)
            painter.restore()
        painter.end()
        size = (ACROSS * ZOOM, DOWN * ZOOM)
        return QPixmap.fromImage(picture.scaled(*size))

    def draw_snow(self, painter):
        """No weather. You've got enough on."""

    def draw_fog(self, painter):
        """And no fog. You can see all seven days."""

    def draw_labels(self, painter):
        top = DOWN * ZOOM
        painter.fillRect(0, top, self.width(), LABELS, DARK)
        painter.setFont(FONT)
        for place, one in enumerate(self.days):
            box = QRect((EDGE + place * DAY) * ZOOM, top, DAY * ZOOM, LABELS)
            is_here = one["day"] == self.day
            if is_here:
                painter.fillRect(box.adjusted(4, 2, -4, -2), YELLOW)
            painter.setPen(DARK if is_here else CREAM)
            when = date.fromisoformat(one["day"])
            is_today = one["day"] == habits.today()
            words = f"Today {when.day}" if is_today else f"{when:%a} {when.day}"
            painter.drawText(box, Qt.AlignmentFlag.AlignCenter, words)


def draw_sky(painter, day):
    today = habits.today()
    skies = TODAY if day == today else BEHIND if day < today else AHEAD
    for band, colour in enumerate(skies[sun.sky_now()]):
        painter.fillRect(0, band * 16, DAY, 17, QColor(colour))
    painter.fillRect(DAY - 1, 0, 1, GROUND, QColor(light.on_land()["line"]))


def draw_what_it_holds(painter, day):
    """What its habits grew into, and a parcel for every task. Done ones are yellow."""
    if day["part"] is not None:
        x = (DAY - 2 * WIDE) // 2
        draw_picture(painter, x, 48 - 2 * TALL, day["part"], day["day"], 2)
    count = min(len(day["tasks"]), MOST_PARCELS)
    left = (DAY - count * (PARCEL + 1)) // 2
    for number, is_done in enumerate(day["tasks"][:MOST_PARCELS]):
        x = left + number * (PARCEL + 1)
        colour = "#f6c844" if is_done else "#fdf8ec"
        blocks(painter, "#262432", (x, GROUND + 11, PARCEL, PARCEL + 1))
        blocks(painter, colour, (x + 1, GROUND + 12, PARCEL - 2, PARCEL - 1))
