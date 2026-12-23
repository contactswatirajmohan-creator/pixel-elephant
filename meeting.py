"""The window where you and the elephant introduce yourselves."""

from PySide6.QtCore import Qt, QTimer, Signal
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import about_you
from lines import MEETING
from mac_desktop import invite_typing
from pixels import draw_elephant, draw_paper

WIDTH = 460
FACE = 3  # the elephant is a bit bigger here than on the desktop
MOST_ROWS = 8

# One question on each page: what it is called, and an example to show in grey
PAGES = [
    ("your name", "Your name"),
    ("my name", "The elephant's name"),
    ("goals", "Such as: write a book"),
    ("habits", "Such as: read ten pages"),
    ("less of", "Such as: scrolling videos"),
]

STYLE = """
* { font-family: Menlo; font-size: 13px; }
QLabel, QLineEdit, QPushButton { color: #3e3c4e; background: transparent; }
QLineEdit {
    border: none;
    border-bottom: 2px solid #3e3c4e;
    padding: 5px 2px;
    selection-background-color: #f6c844;
    selection-color: #3e3c4e;
}
QTextEdit {
    color: #3e3c4e; background: #f6ecd0; border: 2px solid #3e3c4e; padding: 4px;
    selection-background-color: #f6c844; selection-color: #3e3c4e;
}
QLineEdit:focus { border-bottom-color: #a06a00; }
QPushButton { border: none; padding: 7px 10px; }
QPushButton:hover { color: #a06a00; }
QPushButton:disabled { color: #b9b6ae; }
QPushButton#tab {
    background: #f6ecd0; border: 2px solid #3e3c4e; padding: 6px 8px;
}
QPushButton#tab:hover { background: #ffd968; color: #3e3c4e; }
QPushButton#tab:checked, QPushButton#tab[yellow="true"] { background: #f6c844; }
QPushButton#page { padding: 6px 7px; border-bottom: 2px solid #b9b6ae; }
QPushButton#page:checked { background: #f6c844; border-bottom-color: #3e3c4e; }
QPushButton#foot { color: #a06a00; padding: 0 6px; text-decoration: underline; }
QPushButton#next { background: #f6c844; border: 2px solid #3e3c4e; padding: 7px 18px; }
QPushButton#next:hover { background: #ffd968; color: #3e3c4e; }
"""


class Face(QWidget):
    """The elephant, sitting and listening. It blinks now and then."""

    def __init__(self):
        super().__init__()
        self.frame = "sit"
        self.setFixedSize(32 * FACE, 32 * FACE)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.blink)
        self.timer.start(3500)

    def blink(self):
        self.frame = "sit blink"
        self.update()
        QTimer.singleShot(150, self, self.open_eyes)

    def open_eyes(self):
        self.frame = "sit"
        self.update()

    def paintEvent(self, event):
        draw_elephant(QPainter(self), self.frame, FACE)


class Meeting(QWidget):
    finished = Signal()

    def __init__(self):
        super().__init__()
        self.answers = about_you.read()
        self.met_before = about_you.have_met()
        self.page = 0
        self.fields = []
        self.grab_point = None

        self.setWindowTitle("Meet your elephant")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet(STYLE)
        self.setFixedWidth(WIDTH)

        self.words = QLabel()
        self.words.setWordWrap(True)
        self.words.setTextFormat(Qt.TextFormat.PlainText)
        top = QHBoxLayout()
        top.addWidget(Face(), alignment=Qt.AlignmentFlag.AlignTop)
        top.addSpacing(8)
        top.addWidget(self.words, 1)

        self.rows = QVBoxLayout()
        self.rows.setSpacing(6)
        self.add_button = QPushButton("+ add another")
        self.add_button.clicked.connect(lambda: self.add_row().setFocus())

        self.back_button = QPushButton("< back")
        self.back_button.clicked.connect(self.go_back)
        self.next_button = QPushButton("Next")
        self.next_button.setObjectName("next")
        self.next_button.clicked.connect(self.go_on)
        bottom = QHBoxLayout()
        bottom.addWidget(self.back_button)
        bottom.addStretch()
        bottom.addWidget(self.next_button)

        everything = QVBoxLayout(self)
        everything.setContentsMargins(22, 20, 22, 18)
        everything.setSpacing(12)
        everything.addLayout(top)
        everything.addLayout(self.rows)
        everything.addWidget(self.add_button, alignment=Qt.AlignmentFlag.AlignLeft)
        everything.addLayout(bottom)
        self.show_page()

    def appear(self):
        self.show()
        screen = self.screen().availableGeometry()
        x = screen.center().x() - self.width() // 2
        y = screen.top() + screen.height() // 6  # high up, so there is room to grow
        self.move(x, y)
        self.come_forward()

    def come_forward(self):
        invite_typing(self)
        if self.fields:
            self.fields[0].setFocus()

    # --- The pages ---

    def show_page(self):
        while self.fields:
            self.remove_row(self.fields[-1])
        self.words.setText(self.what_to_say())

        if self.page == len(PAGES):
            self.add_button.hide()
            self.next_button.setText("Done")
        else:
            name, _ = PAGES[self.page]
            answer = self.answers.get(name)
            if answer is None and name == "habits":
                answer = about_you.SUGGESTED_HABITS
            is_list = name in about_you.LISTS
            for text in (answer or [""]) if is_list else [answer or ""]:
                self.add_row(text)
            self.add_button.setVisible(is_list)
            self.name_the_button()
            self.fields[0].setFocus()
        self.back_button.setVisible(self.page > 0)
        self.fit()

    def what_to_say(self):
        """A reaction to your last answer, then the next question."""
        if self.page == 0:
            return MEETING["hello again" if self.met_before else "hello"]
        last, _ = PAGES[self.page - 1]
        answer = self.answers.get(last)
        reaction = MEETING[f"{last}: {'given' if answer else 'skipped'}"]
        if last == "habits" and len(answer or []) > 5:
            reaction = MEETING["habits: a lot"]
        question = "goodbye"
        if self.page < len(PAGES):
            question, _ = PAGES[self.page]
        return f"{reaction}\n\n{MEETING[question]}".format(
            you=self.answers.get("your name"), me=self.answers.get("my name")
        )

    def fit(self):
        """Make the window just tall enough for what is in it."""
        self.layout().activate()
        self.setFixedHeight(self.layout().totalHeightForWidth(WIDTH))
        self.update()

    # --- The rows you type in ---

    def add_row(self, text=""):
        name, example = PAGES[self.page]
        row = QWidget()
        field = QLineEdit(text)
        field.setPlaceholderText(example)
        field.setMaxLength(60)
        field.textChanged.connect(self.name_the_button)
        field.returnPressed.connect(lambda: self.press_return(field))
        line = QHBoxLayout(row)
        line.setContentsMargins(0, 0, 0, 0)
        line.addWidget(field)
        if name in about_you.LISTS:
            remove = QPushButton("x")
            remove.setToolTip("Remove this one")
            remove.clicked.connect(lambda: self.take_away(field))
            line.addWidget(remove)
        self.rows.addWidget(row)
        row.show()  # now, so that fit() can measure it
        self.fields.append(field)
        self.add_button.setEnabled(len(self.fields) < MOST_ROWS)
        self.fit()
        return field

    def remove_row(self, field):
        self.fields.remove(field)
        row = field.parentWidget()
        self.rows.removeWidget(row)
        row.hide()
        row.deleteLater()
        self.add_button.setEnabled(True)

    def take_away(self, field):
        self.remove_row(field)
        if not self.fields:
            self.add_row()  # always leave somewhere to type
        self.name_the_button()
        self.fit()

    def press_return(self, field):
        """Return goes to the next row, and to the next page from an empty one."""
        place = self.fields.index(field)
        is_list = PAGES[self.page][0] in about_you.LISTS
        if not is_list or not field.text().strip():
            self.go_on()
        elif place + 1 < len(self.fields):
            self.fields[place + 1].setFocus()
        elif len(self.fields) < MOST_ROWS:
            self.add_row().setFocus()
        else:
            self.go_on()

    def typed(self):
        """What is in the rows now, without the empty ones or repeats."""
        texts = [" ".join(field.text().split()) for field in self.fields]
        return list(dict.fromkeys(text for text in texts if text))

    def name_the_button(self):
        self.next_button.setText("Next" if self.typed() else "Skip")

    # --- Moving on ---

    def keep(self):
        """Save this page, so nothing is lost if you stop halfway."""
        if self.page < len(PAGES):
            name, _ = PAGES[self.page]
            typed = self.typed()
            if name in about_you.LISTS:
                self.answers[name] = typed
            else:
                self.answers[name] = typed[0] if typed else ""
        about_you.write(self.answers)

    def go_on(self):
        self.keep()
        if self.page == len(PAGES):
            self.close()
            return
        self.page += 1
        self.show_page()

    def go_back(self):
        self.keep()
        self.page -= 1
        self.show_page()

    def closeEvent(self, event):
        self.finished.emit()

    # --- The window itself ---

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.keep()
            self.close()

    def paintEvent(self, event):
        draw_paper(QPainter(self), 0, self.width(), self.height())

    def mousePressEvent(self, event):
        self.grab_point = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        self.grab_point = None
