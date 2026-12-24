"""The page on the right of the map, for the story and everything else he tells you."""

from PySide6.QtCore import QRect, Qt, QTimer
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget

from habit_list import HOVER, TICKED
from map_rows import BAR_WIDTH, FONT, SMALL, draw_bar, elided
from month_sets import NO_DAY, STEPS, draw_picture, set_for
from pixels import INK, LINK, PIXEL, draw_elephant, draw_thing, wrap_for

STORY_FONT = QFont("Menlo", 11)
NOTHING = QColor("#d8c9a0")  # the dot for a day that doesn't count
PICTURE = 96  # how much room a picture gets
BAR = 22  # how tall one line of a chart is
NAMES = 176  # and how much room the names in it get
POINT = 62  # how tall the box with the point of it is
TYPING = 18  # milliseconds between letters when a new page appears

CHAPTERS = {
    1: "CHAPTER ONE",
    2: "CHAPTER TWO",
    3: "CHAPTER THREE",
    4: "THE LAST CHAPTER",
}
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
    "fresh": "BEFORE YOU DO",
    "inbox": "LETTERS",
    "about": "ABOUT",
    "his letter": "A LETTER FROM HIM",
    "your letter": "YOUR LETTER TO HIM",
    "prompt": "FOR YOUR LETTER",
    "question": "HIS QUESTION",
    "for sale": "FOR SALE",
    "reading": "HE'S READING IT",
    "finished": "HE'S READ IT",
    "given": "YOU GAVE ME THIS",
    "gift": "A GIFT FOR YOU",
    "no gifts": "THE GIFT SHELF",
    "look back": "LOOKING BACK",
    "world": "HIS WORLD",
    "card": "A POSTCARD",
    "for real": "FOR REAL",
    "home": "AT HOME",
    "life goal": "ON HIS WALL",
    "park": "IN THE PARK",
    "outside": "OUTSIDE",
    "fact": "SOMETHING TO KNOW",
    "guess": "GUESS FIRST",
    "flashcard": "FROM THE TREASURE CHEST",
    "your book": "YOU READ THIS",
    "tale": "A STORY FOR A STORY",
    "book question": "WHAT DID YOU THINK?",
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

    def words_box(self, page=None):
        """Where the words go. A picture sits to the right of them."""
        page = page or self.page or {}
        has_picture = any(part in page for part in ("picture", "wearing", "sky"))
        room = PICTURE + 12 if has_picture else 0
        bottom = POINT + 6 if "point" in page else 6
        return self.rect().adjusted(14, 48, -14 - room, -bottom)

    def draw_picture(self, painter):
        """Something from the shops, or him with it on."""
        painter.save()
        painter.translate(self.width() - 14 - PICTURE, 40)
        if "wearing" in self.page:
            draw_elephant(painter, "stand", 3, wearing=self.page["wearing"])
        elif "picture" in self.page:
            rows = self.page["picture"]
            draw_thing(painter, rows, PICTURE // len(rows))
        elif "sky" in self.page:
            draw_picture(painter, 4, 0, *self.page["sky"], 6)
        painter.restore()

    def draw_bars(self, painter):
        """A small chart: a name, a bar, and the numbers."""
        box = self.words_box()
        middle = Qt.AlignmentFlag.AlignVCenter
        for place, (name, done, total, words) in enumerate(self.page["bars"]):
            top = box.y() + place * BAR
            painter.setFont(SMALL)
            painter.setPen(INK)
            name = elided(self, SMALL, name, NAMES - 8)
            painter.drawText(QRect(box.x(), top, NAMES, BAR), middle, name)
            left = box.x() + NAMES
            draw_bar(painter, left, top + 6, done, total)
            painter.setPen(LINK)
            left += BAR_WIDTH + 8
            painter.drawText(QRect(left, top, box.right() - left, BAR), middle, words)

    def draw_legend(self, painter):
        """Every picture a day can have, and what it means."""
        box = self.words_box()
        painter.setFont(STORY_FONT)
        painter.setPen(INK)
        day = self.page["legend"]
        cells = [(None, *NO_DAY)]
        for number, kind in enumerate(set_for(day).KINDS):
            cells.append((number / len(STEPS), kind["name"], STEPS[number]))
        half = len(cells) // 2  # two columns, and you read down each one
        wide, tall = box.width() // 2, box.height() // half
        middle = Qt.AlignmentFlag.AlignVCenter | Qt.TextFlag.TextWordWrap
        for place, (part, name, means) in enumerate(cells):
            left = box.x() + place // half * wide
            top = box.y() + place % half * tall
            if part is None:
                painter.fillRect(left + 12, top + tall // 2 - 2, 4, 4, NOTHING)
            else:
                draw_picture(painter, left, top + (tall - 32) // 2, part, day, 2)
            spot = QRect(left + 40, top, wide - 44, tall)
            painter.drawText(spot, middle, f"{name.upper()}\n{means}")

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

        self.draw_picture(painter)
        if "legend" in self.page:
            self.draw_legend(painter)
            return
        if "bars" in self.page:
            self.draw_bars(painter)
            return
        painter.setFont(STORY_FONT)
        box = self.words_box()
        text = self.page["text"]
        wrap = wrap_for(text, QFontMetrics(STORY_FONT, self), box.width())
        # The hidden letters keep their place, so words never jump to a new line
        painter.drawText(box, wrap, hide_after(text, self.shown))
        if "point" in self.page:
            self.draw_point(painter)

    def draw_point(self, painter):
        """What it comes down to, in plain words, at the bottom of the page."""
        wide = self.width() - 16
        box = QRect(8, self.height() - POINT - 2, wide, POINT - 6)
        painter.fillRect(box, INK)
        painter.fillRect(box.adjusted(PIXEL, PIXEL, -PIXEL, -PIXEL), TICKED)
        painter.setPen(INK)
        painter.setFont(SMALL)
        painter.drawText(box.x() + 8, box.y() + 15, "THE POINT")
        painter.setFont(STORY_FONT)
        words = box.adjusted(8, 19, -8, -2)
        painter.drawText(words, Qt.TextFlag.TextWordWrap, self.page["point"])


def bars_that_fit(page):
    """How many lines of a chart there's room for."""
    return max(1, page.words_box({}).height() // BAR)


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
