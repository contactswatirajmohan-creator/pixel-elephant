"""The pages for your own books: the shelf, your notes, and his story in return."""

from PySide6.QtCore import QTimer
from PySide6.QtGui import QFontMetrics
from PySide6.QtWidgets import QLineEdit, QTextEdit

import diary
import habits
import your_books
from map_page import PICTURE, STORY_FONT, cut_into_pages
from map_rows import FONT, LEFT, Entry, elided
from scrolling import BAR_STYLE

BOOK_PAGES = ("books", "edit book")
EMPTY_SHELF = (
    "This shelf is for the books that you've read. Not the ones you mean to read. "
    "Those have their own feelings.\n\n"
    "When you finish one, type its name on the left. Then write down what you thought, "
    "while it's still warm. One line is plenty.\n\n"
    "I'll put it on the shelf. And because you've read a story, I'll tell you one."
)
QUESTIONS = [
    "What's the one thing that you'll still remember in a year?",
    "Was there a page that you read twice? What was on it?",
    "Who would you give it to, and what would you say when you did?",
    "Did it change your mind about something, even a bit?",
    "Which person in it would you like to have lunch with? Who'd pay?",
    "What did it get wrong?",
    "Where were you when you read the best part?",
    "If it had one more chapter, what would you want to be in it?",
]


class YourBookPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- The shelf ---

    def show_your_books(self):
        shelf = your_books.on_the_shelf()
        count = your_books.this_year()
        books = "book" if count == 1 else "books"
        year = habits.today()[:4]
        self.add_words(f"{count} {books} in {year}" if shelf else "Finished a book?")
        example = "The book you've just finished"
        self.add_field(example, self.add_your_book, longest=your_books.LONGEST)
        rows = []
        for book in shelf[::-1]:  # newest first
            is_open = book["id"] == self.your_book
            when = diary.in_short(book["day"]) if book["day"] else ""
            row = Entry(book["title"], when, is_open)
            row.picked.connect(lambda tag=book["id"]: self.read_your_book(tag))
            rows.append(row)
        away = your_books.put_away_ones()
        if away:
            rows.append(self.heading("Put away. Click one to put it back"))
        for book in away:
            row = Entry(book["title"], "+ back", is_chosen=False)
            row.picked.connect(lambda tag=book["id"]: self.bring_back_book(tag))
            rows.append(row)
        self.add_scroll(rows, 190)
        book = your_books.find(self.your_book)
        if not book or book.get("away"):
            return
        buttons = [
            ("Change my notes", lambda: self.look_at("edit book")),
            ("Put away", self.put_away_book),
        ]
        if your_books.tale_for(book):
            buttons.insert(0, ("His story >", self.open_tale))
        self.add_buttons(*buttons, yellow=True)

    def open_your_book(self, tag):
        """From his house, or from a day that you're looking back at."""
        self.your_book = tag or self.your_book
        self.look_at("books")

    def read_your_book(self, tag, part=0):
        """Your notes come first, and then the story that he told you for it."""
        shelf = your_books.on_the_shelf()
        if not shelf:
            self.your_book = None
            self.parts, self.part = [""], 0
            page = {"kind": "home", "title": "An empty shelf", "text": EMPTY_SHELF}
            self.show_page(page, slowly=False)
            self.say("no books yet")
            return
        book = next((book for book in shelf if book["id"] == tag), shelf[-1])
        self.your_book = book["id"]
        self.parts = self.parts_of_book(book)
        self.part = max(0, min(part, len(self.parts) - 1))
        page = self.parts[self.part]
        is_new = page["kind"] == "tale" and not book.get("heard")
        if is_new:
            your_books.change(book["id"], heard=True)
        self.show_page(page, slowly=is_new)

    def parts_of_book(self, book):
        """Everything there is to read about one book, cut into pages."""
        letters = QFontMetrics(STORY_FONT, self.page)
        room = self.page.width() - 28
        about = {
            "kind": "your book",
            "title": elided(self, FONT, book["title"], room - PICTURE),
            "picture": your_books.picture_of(book),
        }
        when = diary.in_full(book["day"]) if book["day"] else ""
        first = [f"By {book['author']}." if book["author"] else ""]
        first.append(f"On your shelf since {when}." if when else "")
        notes = book["notes"].strip() or (
            "You haven't written anything about it yet. \"Change my notes\" is on "
            "the left."
        )
        text = "\n".join(line for line in first if line) + f"\n\n{notes}"
        box = self.page.words_box(about)
        pages = [{**about, "text": t} for t in cut_into_pages(text, letters, box)]
        tale = your_books.tale_for(book)
        if tale:
            box = self.page.words_box({})
            cuts = cut_into_pages(tale["text"], letters, box)
            pages += [{"kind": "tale", "title": tale["title"], "text": t} for t in cuts]
        return pages

    def open_tale(self):
        kinds = [page["kind"] for page in self.parts]
        self.read_your_book(self.your_book, kinds.index("tale"))

    # --- Adding one, and changing what you wrote ---

    def add_your_book(self, title):
        self.your_book = your_books.add(title)
        self.new_book = self.your_book
        self.look_at("edit book")
        self.house.celebrate()
        self.show_coins()
        self.changed.emit()
        return self.your_book

    def show_edit_book(self):
        book = your_books.find(self.your_book)
        fields = []
        for part, example in (("title", "Title"), ("author", "Who wrote it?")):
            field = QLineEdit(book[part])
            field.setPlaceholderText(example)
            field.setMaxLength(your_books.LONGEST)
            field.setCursorPosition(0)  # show the start of a long name, not the end
            field.setFixedSize(LEFT - 10, 30)
            field.textEdited.connect(lambda words, part=part: self.note(part, words))
            field.returnPressed.connect(self.focusNextChild)
            self.rows.addWidget(field)
            fields.append(field)
        self.notes_box = QTextEdit()
        self.notes_box.verticalScrollBar().setStyleSheet(BAR_STYLE)
        self.notes_box.setAcceptRichText(False)
        self.notes_box.setTabChangesFocus(True)
        self.notes_box.setPlaceholderText("What did you think of it?")
        self.notes_box.setPlainText(book["notes"])
        self.notes_box.setFixedSize(LEFT - 10, 190)
        self.notes_box.textChanged.connect(
            lambda: self.note("notes", self.notes_box.toPlainText())
        )
        self.rows.addWidget(self.notes_box)
        is_new = self.your_book == self.new_book
        words = "Put it on the shelf" if is_new else "Done"
        self.add_buttons((words, self.shelve_book), yellow=True)
        first = self.notes_box if book["author"] else fields[1]
        QTimer.singleShot(0, first, first.setFocus)

    def note(self, part, words):
        """It saves with every key you press, so there's nothing to lose."""
        your_books.change(self.your_book, **{part: words})

    def shelve_book(self):
        is_new = self.your_book == self.new_book
        self.new_book = None
        self.look_at("books")
        self.say("book shelved" if is_new else "book saved")

    def read_book_question(self, number):
        """Something to think about, in case the page looks very white."""
        self.book_question = max(0, min(number, len(QUESTIONS) - 1))
        text = (
            f"{QUESTIONS[self.book_question]}\n\n\n\nYou don't have to answer. "
            "\"I liked it\" is a review.\n\nEverything saves as you type, and it stays "
            "on this computer."
        )
        title = "If you want a question"
        page = {"kind": "book question", "title": title, "text": text}
        self.page.turn_to(page)
        self.show_place(self.book_question + 1, len(QUESTIONS))

    # --- Putting one away ---

    def put_away_book(self):
        your_books.change(self.your_book, away=True)
        self.read_your_book(None)
        self.say("book put away")
        self.changed.emit()

    def bring_back_book(self, tag):
        your_books.change(tag, away=False)
        self.read_your_book(tag)
        self.changed.emit()
