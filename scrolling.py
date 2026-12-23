"""A list that can be longer than the space it has."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QScrollArea, QVBoxLayout, QWidget

import colours

BAR_STYLE = """
QScrollBar:vertical { background: #f6ecd0; width: 8px; }
QScrollBar::handle:vertical { background: #a06a00; min-height: 24px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; }
"""
STYLE = (
    "QScrollArea, QScrollArea > QWidget > QWidget"
    "{ background: transparent; border: none; }" + BAR_STYLE
)


def scroll(rows, width, height, start_at, when_moved):
    """Put rows in a box you can scroll. It opens as far down as you left it."""
    inside = QWidget()
    column = QVBoxLayout(inside)
    column.setContentsMargins(0, 0, 0, 0)
    column.setSpacing(0)
    for row in rows:
        column.addWidget(row)
    column.addStretch()
    area = QScrollArea()
    area.setStyleSheet(colours.dress(STYLE))
    area.setWidget(inside)
    area.setWidgetResizable(True)
    area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    area.setFixedSize(width, height)
    bar = area.verticalScrollBar()
    bar.rangeChanged.connect(lambda: bar.setValue(start_at()))
    bar.valueChanged.connect(when_moved)
    return area
