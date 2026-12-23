"""The bookshop: what he thinks of a book, and what you think of it."""

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

import reading
from book_things import BOOKS

SHORT_ANSWER = 110  # letters


class BookPages:
    """MapWindow is built on top of this, so "self" is the window."""

    def book_side(self, name):
        """The word beside a book that's his already."""
        book = reading.find(name)
        if not reading.has_finished(book):
            return "reading"
        return "both" if reading.you_finished(book) else "finished"

    def add_book_buttons(self, name):
        """What you can do with a book that he has."""
        read_it = ("Read it free", lambda: self.open_library(name))
        if reading.you_finished(reading.find(name)):
            talk = ("What I thought", self.talk_about_it)
        else:
            talk = ("I've read it too", lambda: self.finish_book(name))
        self.add_buttons(read_it, talk, yellow=True)

    def open_library(self, name):
        QDesktopServices.openUrl(QUrl(reading.link(name)))
        self.say("off to the library")

    def finish_book(self, name):
        reading.you_read(name)
        self.street.celebrate()
        self.talk_about_it()
        self.show_coins()
        self.changed.emit()

    def talk_about_it(self):
        self.book = self.for_sale()[self.item]
        self.look_at("talk")

    def talking_about(self):
        """The book you're talking about, if you've both got it."""
        book = reading.find(self.book)
        return book if book and reading.you_finished(book) else None

    def show_talk(self):
        book = self.talking_about()
        self.add_title(BOOKS[self.book]["name"])
        self.add_words(f"He'd like to know: {BOOKS[self.book]['question']}")
        said = reading.what_you_said(book)
        example = "Say it again, better" if said else "I think..."
        self.add_field(example, self.answer_him, longest=SHORT_ANSWER)
        self.add_buttons(
            ("< Books", lambda: self.look_at("shops")),
            ("I haven't finished it", self.unfinish_book),
        )

    def answer_him(self, words):
        reading.say(self.book, words)
        self.look_at("shops")
        self.say("heard your answer")
        return True

    def unfinish_book(self):
        reading.not_yet(self.book)
        self.look_at("shops")

    def book_page(self, name):
        """What it says on the right: about the book, or what you both think."""
        book = reading.find(name)
        about = BOOKS[name]
        page = {"title": about["name"], "picture": about["picture"]}
        if book is None:
            text = f"by {about['by']}\n\n{about['words']}\n\nIt's free for you to read."
            return {**page, "kind": "for sale", "text": text}
        reading.mark_as_told(name)  # you're looking at it now
        parts = reading.thoughts(book)
        said = reading.what_you_said(book)
        if said and reading.you_finished(book):
            parts = [*parts, f"You said: \"{said}\""]
        kind = "finished" if reading.has_finished(book) else "reading"
        return {**page, "kind": kind, "text": "\n\n".join(parts)}
