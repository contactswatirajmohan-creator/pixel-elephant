"""The letter pages of the map: the pile, writing to him, and his question."""

from PySide6.QtCore import QRect, Qt, QUrl, Signal
from PySide6.QtGui import QDesktopServices, QFontMetrics, QPainter
from PySide6.QtWidgets import QLineEdit, QTextEdit, QWidget

import about_you
import diary
import habits
import his_letters
import letters
from habit_list import HOVER, TICKED
from map_page import STORY_FONT, cut_into_pages
from map_rows import LEFT, Entry, envelope_icon
from pixels import INK, PIXEL
from scrolling import BAR_STYLE

CHOICE = 74  # how tall each headline is


class Headline(QWidget):
    """One of the three answers. It has room for a long headline."""

    picked = Signal()

    def __init__(self, words, is_open, is_yellow, is_yours):
        super().__init__()
        self.words = words
        self.is_open = is_open  # can you still choose?
        self.is_yellow = is_yellow
        self.is_yours = is_yours
        self.hovering = False
        self.setFixedSize(LEFT - 8, CHOICE)
        if is_open:
            self.setCursor(Qt.CursorShape.PointingHandCursor)

    def paintEvent(self, event):
        painter = QPainter(self)
        box = QRect(0, 0, self.width(), CHOICE - 6)
        painter.fillRect(box, INK)
        colour = TICKED if self.is_yellow or self.hovering else HOVER
        painter.fillRect(box.adjusted(PIXEL, PIXEL, -PIXEL, -PIXEL), colour)
        painter.setFont(STORY_FONT)
        painter.setPen(INK)
        words = f"You: {self.words}" if self.is_yours else self.words
        wrap = Qt.TextFlag.TextWordWrap | Qt.AlignmentFlag.AlignVCenter
        painter.drawText(box.adjusted(10, 4, -8, -4), wrap, words)

    def enterEvent(self, event):
        self.hovering = self.is_open
        self.update()

    def leaveEvent(self, event):
        self.hovering = False
        self.update()

    def mousePressEvent(self, event):
        if self.is_open:
            self.picked.emit()
        else:
            event.ignore()


class LetterPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- The pile ---

    def show_letters(self):
        rows = []
        for who, day, item in letters.timeline():
            is_his = who == "his"
            name = item["title"] if is_his else "Your letter to him"
            is_new = is_his and not item.get("seen")
            side = "unread" if is_new else diary.in_short(day)
            chosen = (who, day) == self.letter
            row = Entry(name, side, chosen, envelope_icon(is_his, not is_new))
            row.is_new = is_new
            row.picked.connect(lambda key=(who, day): self.read_letter(key))
            rows.append(row)
        self.add_scroll(rows, 218)

        yours = letters.as_text(letters.yours_on(habits.today()))
        buttons = [("Carry on writing" if yours else "Write to him", self.write_today)]
        who, day = self.letter or (None, None)
        letter = self.his_letter()
        if letter and letter.get("question"):
            buttons.append(("His question >", lambda: self.look_at("question")))
        if who == "yours" and day != habits.today():
            buttons.append(("Change this one", lambda: self.write_to_him(day)))
        self.add_buttons(*buttons, yellow=True)
        if letter:
            self.add_buttons(("Mark as unread", self.keep_unread))

    def his_letter(self):
        """The letter of his that you're reading, if it's one of his."""
        for who, day, item in letters.timeline():
            if (who, day) == self.letter and who == "his":
                return item
        return None

    def open_letters(self):
        """Like a mail inbox: a new one stays shut until you open it yourself."""
        letters.arrive()
        his = [item for who, _, item in letters.timeline() if who == "his"]
        new = [item for item in his if not item.get("seen")]
        if new:
            self.letter = None
            self.refresh()
            count = "1 letter" if len(new) == 1 else f"{len(new)} letters"
            text = his_letters.INBOX.format(count=count)
            page = {"kind": "inbox", "title": "You've got post", "text": text}
            self.show_page(page, slowly=False)
        elif his:
            self.read_letter(("his", his[0]["day"]))

    def keep_unread(self):
        """Mark it as unread, and shut it, so that it waits for you again."""
        letters.mark_as_unread(self.letter[1])
        self.open_letters()
        self.changed.emit()

    def read_letter(self, key, part=0):
        found = [item for who, day, item in letters.timeline() if (who, day) == key]
        if not found:
            self.open_letters()
            return
        who, day = key
        item = found[0]
        is_new = who == "his" and not item.get("seen")
        if who == "his":
            letters.mark_as_seen(day)
        self.letter = key
        self.parts = self.parts_of(who, item)
        self.part = min(part, len(self.parts) - 1)
        kind = "his letter" if who == "his" else "your letter"
        title = item["title"] if who == "his" else diary.in_full(day)
        text = self.parts[self.part]
        self.show_page({"kind": kind, "title": title, "text": text}, slowly=is_new)
        if is_new:
            self.changed.emit()

    def parts_of(self, who, item):
        """Cut a letter into pages. The news always starts on a fresh one."""
        box = self.page.words_box({"kind": "his letter"})  # a letter has no picture
        letters_size = QFontMetrics(STORY_FONT, self.page)
        if who == "yours":
            return cut_into_pages(letters.as_text(item), letters_size, box)
        signed = his_letters.SIGNED.format(me=about_you.pet_name("Your elephant"))
        news = f"{letters.news_part(item)}\n\n{signed}"
        return [
            *cut_into_pages(item["text"], letters_size, box),
            *cut_into_pages(news, letters_size, box),
        ]

    # --- Writing to him ---

    def write_today(self):
        self.write_to_him(habits.today())

    def write_to_him(self, day):
        self.writing_day = day
        self.look_at("write")

    def show_write(self):
        yours = letters.yours_on(self.writing_day)
        self.add_words(f"Dear {about_you.pet_name()}, three good things about today:")
        self.wins = []
        for number in range(letters.WINS):
            field = QLineEdit(yours["wins"][number] if yours["wins"][number:] else "")
            example = "However small" if number == 0 else ""
            field.setPlaceholderText(f"{number + 1}. {example}")
            field.setMaxLength(120)
            field.setCursorPosition(0)
            field.setFixedSize(LEFT - 10, 30)
            field.textEdited.connect(self.save_letter)
            field.returnPressed.connect(self.focusNextChild)
            self.wins.append(field)
            self.rows.addWidget(field)
        self.rest = QTextEdit()
        self.rest.verticalScrollBar().setStyleSheet(BAR_STYLE)
        self.rest.setAcceptRichText(False)  # only the words, not where they came from
        self.rest.setTabChangesFocus(True)
        self.rest.setPlaceholderText("And anything else you'd like to tell me.")
        self.rest.setPlainText(yours["text"])
        self.rest.setFixedSize(LEFT - 10, 128)
        self.rest.textChanged.connect(self.save_letter)
        self.rows.addWidget(self.rest)
        self.add_buttons(("Seal it", self.seal_letter), yellow=True)
        first_empty = [field for field in self.wins if not field.text()]
        (first_empty or [self.rest])[0].setFocus()

    def save_letter(self):
        """It saves with every key you press, so there's nothing to lose."""
        wins = [field.text() for field in self.wins]
        letters.save_yours(self.writing_day, wins, self.rest.toPlainText())

    def seal_letter(self):
        is_written = bool(letters.as_text(letters.yours_on(self.writing_day)))
        if is_written:
            self.letter = ("yours", self.writing_day)
        self.look_at("letters")
        if is_written:
            self.say("letter sealed")

    def read_prompt(self, number):
        number = max(0, min(number, len(his_letters.PROMPTS) - 1))
        self.prompt = number
        text = (
            f"{his_letters.PROMPTS[number]}\n\n\n\nYou don't have to answer. It's here "
            "in case the page looks very white.\n\nEverything saves as you type, and "
            "it stays on this computer. I might repeat one of your good things back to "
            "you tomorrow. I'm like that."
        )
        page = {"kind": "prompt", "title": "A question, if you want one", "text": text}
        self.page.turn_to(page)
        self.show_place(number + 1, len(his_letters.PROMPTS))

    # --- His question ---

    def read_question(self):
        question = self.his_letter()["question"]
        picked = question["picked"]
        summary = question["summary"]
        if picked is not None:
            is_right = picked == question["right"]
            verdict = his_letters.RIGHT if is_right else his_letters.WRONG
            text = f"{verdict}\n\n{summary}"
        elif question["kind"] == "new":
            text = his_letters.HELP_NEW
        else:
            text = his_letters.HELP_FITS.format(summary=summary)
        title = "Did you read the news?"
        page = {"kind": "question", "title": title, "text": text}
        self.show_page(page, slowly=False)

    def show_question(self):
        letter = self.his_letter()
        question = letter["question"]
        day = letter["day"]
        when = "today" if day == habits.today() else f"on {diary.in_short(day)}"
        is_new = question["kind"] == "new"
        words = his_letters.QUESTION_NEW if is_new else his_letters.QUESTION_FITS
        self.add_words(words.format(day=when))
        picked = question["picked"]
        for number, headline in enumerate(question["choices"]):
            is_yellow = picked is not None and number == question["right"]
            row = Headline(headline, picked is None, is_yellow, number == picked)
            row.picked.connect(lambda number=number: self.answer_question(number))
            self.rows.addWidget(row)
        if picked is None:
            return
        link = question["link"]
        self.add_buttons(
            ("Read it on the BBC >", lambda: QDesktopServices.openUrl(QUrl(link))),
            yellow=True,
        )

    def answer_question(self, number):
        letters.answer(self.letter[1], number)  # no fireworks: it may be sad news
        self.read_question()
