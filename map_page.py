"""The page on the right of the map, for the story and everything else he tells you."""

from PySide6.QtCore import QTimer
from PySide6.QtGui import QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

from habit_list import HOVER
from map_rows import FONT
from pixels import INK, LINK, wrap_for

STORY_FONT = QFont("Menlo", 11)
TYPING = 18  # milliseconds between letters when a new page appears

CHAPTERS = {1: "CHAPTER ONE", 2: "CHAPTER TWO"}
KINDS = {
    "clue": "A CLUE",
    "letter": "A LETTER",
    "souvenir": "A SOUVENIR",
    "door": "BEHIND THE DOOR",
    "good": "SOMETHING GOOD",
    "luck": "YOUR LUCK",
    "life": "MEANWHILE, IN MY LIFE",
    "idea": "AN IDEA",
    "help": "HOW TO BREAK IT DOWN",
    "about": "ABOUT",
    "his letter": "A LETTER FROM HIM",
    "your letter": "YOUR LETTER TO HIM",
    "prompt": "FOR YOUR LETTER",
    "question": "HIS QUESTION",
}


class Page(QWidget):
    """One page of the story. A new page types itself out."""

    def __init__(self):
        super().__init__()
        self.page = None
        self.shown = 0  # how many letters you can see so far
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.type_more)

    def turn_to(self, page, slowly=False):
        self.page = page
        self.shown = 0 if slowly else len(page["text"])
        self.timer.stop()
        if slowly:
            self.timer.start(TYPING)
        self.update()

    def type_more(self):
        self.shown += 1
        if self.shown >= len(self.page["text"]):
            self.timer.stop()
        self.update()

    def mousePressEvent(self, event):
        self.shown = len(self.page["text"])  # a click finishes the page
        self.timer.stop()
        self.update()

    def words_box(self):
        return self.rect().adjusted(14, 48, -14, -6)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), HOVER)
        if self.page is None:
            return
        painter.setFont(STORY_FONT)
        painter.setPen(LINK)
        kind = self.page["kind"]
        is_scene = kind == "scene"
        label = CHAPTERS[self.page["chapter"]] if is_scene else KINDS[kind]
        painter.drawText(14, 20, label)
        painter.setFont(FONT)
        painter.setPen(INK)
        painter.drawText(14, 38, self.page["title"])

        painter.setFont(STORY_FONT)
        box = self.words_box()
        text = self.page["text"]
        wrap = wrap_for(text, QFontMetrics(STORY_FONT, self), box.width())
        # The hidden letters keep their place, so words never jump to a new line
        painter.drawText(box, wrap, hide_after(text, self.shown))


def cut_into_pages(text, letters, box):
    """Split a long text so that every part fits in the box. Words stay whole."""

    def fits(words):
        wrap = wrap_for(words, letters, box.width())
        return letters.boundingRect(0, 0, box.width(), 0, wrap, words).height() <= (
            box.height()
        )

    pages = []
    page = ""
    for paragraph in text.split("\n\n"):
        longer = f"{page}\n\n{paragraph}" if page else paragraph
        if fits(longer):
            page = longer
            continue
        if page and fits(paragraph):  # keep it together, on the next page
            pages.append(page)
            page = paragraph
            continue
        page = longer
        while not fits(page):
            end = len(page)
            while end and not fits(page[:end]):
                space = max(page.rfind(" ", 0, end), page.rfind("\n", 0, end))
                end = space if space > 0 else end // 2
            pages.append(page[:end].rstrip())
            page = page[end:].lstrip()
    return [*pages, page] if page else pages or [""]


def hide_after(text, shown):
    """Finish the word you are on, so that it doesn't move while it is typed."""
    while 0 < shown < len(text) and not text[shown].isspace():
        shown += 1
    return text[:shown]
