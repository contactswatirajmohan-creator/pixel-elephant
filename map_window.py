"""Your month as a map: goals to walk to on the left, the story on the right."""

import random
from datetime import date

from PySide6.QtCore import QEvent, QSize, Qt, QTimer, Signal
from PySide6.QtGui import QFont, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

import about
import about_you
import breakdown
import chain
import coins
import dares
import diary
import goals
import habits
import his_letters
import letters
import life
import look_back
import luck
import months
import safe_file
import story
import sun
import week
import your_books
from about import IN_ONE_LINE
from calendar_pages import CalendarPages
from chain_pages import ChainPages
from chain_picture import Stairs
from day_pages import DayPages
from days_picture import Days
from deck import Deck
from from_above import FromAbove
from goal_pages import GoalPages
from house_map import House
from house_pages import HousePages
from land import Land
from letter_pages import LetterPages
from life_pages import LIFE_PAGES, LifePages
from lines import HOW_LUCK_WORKS, LUCK_ENDING, MAP, NO_DOORS_BEFORE
from look_pages import LookPages, WeekSky
from mac_desktop import app_in_use, give_back_focus, invite_typing, show_quietly
from map_page import Page
from map_rows import (
    LEFT,
    Choice,
    Entry,
    Progress,
    Step,
    door_icon,
    elided,
    star_icon,
)
from meeting import STYLE
from park_map import Park
from park_pages import ParkPages
from pixels import draw_paper
from planner_pages import PlannerPages
from progress_pages import ProgressPages
from scrolling import scroll
from secret_sky import Sky
from shop_pages import ShopPages, coin_icon
from shop_things import SHOPS
from street import Street
from world_map import World
from world_pages import WorldPages
from your_book_pages import BOOK_PAGES, YourBookPages

FILE = diary.FOLDER / "map.json"
MARGIN = 16
BELOW = 304  # how tall everything under the land is
BAR = 32  # how tall the row of buttons at the top is
FOOT = 20  # and the line at the bottom
TITLE_FONT = QFont("Menlo")
TITLE_FONT.setPixelSize(13)  # the size that STYLE uses for labels
LONGEST_NAME = 10  # letters of his name that fit on his button
WAIT = 600  # milliseconds after your last letter, before half-typed words are kept

# The five big buttons, and the pages in each. The pages show up beside them.
HIM = "him"  # this button has his name on it, whatever you called him
GROUPS = {
    "Progress": {"progress": "Progress"},
    "Day": {"day": "Day"},
    "Goals": {
        "chain": "All",
        "life": "Life",
        "big": "Year",
        "goals": "Month",
        "week": "Week",
    },
    HIM: {
        "letters": "Letters",
        "luck": "Luck",
        "world": "World",
        "him": "His life",
    },
    "Home": {
        "home": "Inside",
        "books": "Books",
        "presents": "Gifts",
        "shops": "Shops",
        "park": "Park",
    },
}
TABS = {view: words for pages in GROUPS.values() for view, words in pages.items()}
# Pages with no button of their own, and the button that lights up for them
INSIDE = {
    "outside": "shops",
    "edit life": "life",
    "fresh": "chain",
    "one big": "big",
    "edit big": "big",
    "break down": "big",
    "away": "big",
    "goal": "goals",
    "new goal": "goals",
    "step ideas": "goals",
    "edit goal": "goals",
    "calendar": "goals",
    "month": "goals",
    "look back": "goals",
    "one week": "week",
    "one day": "day",
    "waiting goal": "goals",
    "planning": "week",
    "sorting": "week",
    "habits": "day",
    "why": "shops",
    "talk": "home",
    "edit book": "books",
    "ideas": "luck",
    "write": "letters",
    "question": "letters",
}
# What the top left corner calls the pages that have no button
NAMES = {
    "books": "Your books",
    "park": "The park",
    "outside": "Outside",
    "life": "What you want from life",
    "edit life": "Change the note",
    "one big": "One goal",
    "edit big": "Change a goal",
    "break down": "Breaking it down",
    "away": "Put away",
    "goal": "One goal",
    "new goal": "A new goal",
    "step ideas": "First steps",
    "edit goal": "Change a goal",
    "link": "What's it for?",
    "chain": "All your goals",
    "fresh": "Start fresh",
    "calendar": "Calendar",
    "month": "Calendar",
    "waiting goal": "Calendar",
    "look back": "Looking back",
    "one week": "One week",
    "one day": "The whole day",
    "link day": "Which day?",
    "planning": "Plan my week",
    "sorting": "Change goals",
    "habits": "Change habits",
    "why": "Your note",
    "talk": "A book",
    "edit book": "Your notes",
    "ideas": "Ideas",
    "write": "Your letter",
    "question": "His question",
}
NEEDS_A_GOAL = ("goal", "step ideas", "edit goal")
NEEDS_A_BIG_GOAL = ("one big", "edit big", "break down")
# These have their own page on the right, instead of the story
LETTER_PAGES = ("letters", "write", "question")
SHOP_PAGES = ("shops", "presents", "why")
LOOK_PAGES = ("look back", "one week", "one day")
OWN_PAGES = (
    *("day", "chain", "fresh"),
    *("home", "luck", "him", "ideas", "break down", "about"),
    *LETTER_PAGES,
    *SHOP_PAGES,
    "talk",
    *BOOK_PAGES,
    *LIFE_PAGES,
    *LOOK_PAGES,
    "world",
    "park",
    "outside",
)


def remember(**notes):
    """Keep where he is on the map, and which pages you have seen."""
    safe_file.write(FILE, {**safe_file.read(FILE), **notes})


def pages_seen():
    seen = safe_file.read(FILE).get("pages seen")
    return seen if isinstance(seen, int) else 0


def has_news():
    """Is there a page of the story that you haven't read?"""
    return len(story.pages()) > pages_seen()


def draw_icon(draw, size):
    """A small picture for a button."""
    picture = QPixmap(size, size)
    picture.fill(Qt.GlobalColor.transparent)
    painter = QPainter(picture)
    draw(painter)
    painter.end()
    return QIcon(picture)


def was_open_at():
    """The page you had open, if he was restarted while you were using the map."""
    view = safe_file.read(FILE).get("open at")
    return view if view in TABS else None


def shorter(name):
    """A long name has to fit on a button."""
    return name if len(name) <= LONGEST_NAME else f"{name[: LONGEST_NAME - 1]}…"


def knows_about_buttons():
    return bool(safe_file.read(FILE).get("knows about buttons"))


def knows_about_the_year():
    return bool(safe_file.read(FILE).get("knows about the year"))


def knows_about_the_park():
    return bool(safe_file.read(FILE).get("knows about the park"))


def knows_about_the_view():
    return bool(safe_file.read(FILE).get("knows about the view"))


def knows_about_the_tree():
    return bool(safe_file.read(FILE).get("knows about the tree"))


def sees_from_above():
    """Which of the two views of the outdoors you used last."""
    return bool(safe_file.read(FILE).get("from above"))


def knows_about_big_goals():
    return bool(safe_file.read(FILE).get("knows about big goals"))


def knows_about_letters():
    return bool(safe_file.read(FILE).get("knows about letters"))


def knows_about_shops():
    return bool(safe_file.read(FILE).get("knows about shops"))


def knows_about_progress():
    return bool(safe_file.read(FILE).get("knows about progress"))


def knows_about_world():
    return bool(safe_file.read(FILE).get("knows about his world"))


def knows_about_house():
    return bool(safe_file.read(FILE).get("knows about his house"))


def knows_about_looking_back():
    return bool(safe_file.read(FILE).get("knows about looking back"))


def knows_about_calendar():
    return bool(safe_file.read(FILE).get("knows about calendar"))


def knows_about_luck():
    return bool(safe_file.read(FILE).get("knows about luck"))


def knows_about_weeks():
    return bool(safe_file.read(FILE).get("knows about weeks"))


class MapWindow(
    GoalPages,
    ChainPages,
    CalendarPages,
    LookPages,
    DayPages,
    LetterPages,
    ShopPages,
    WorldPages,
    LifePages,
    ParkPages,
    HousePages,
    PlannerPages,
    ProgressPages,
    YourBookPages,
    QWidget,
):
    closed = Signal()
    finished = Signal(str)  # a step got its tick, and what that finished
    changed = Signal()  # so that today's list can show the same thing
    ticked_habit = Signal(str)
    ticked_late = Signal(str)  # one that you did yesterday
    asked_for_news = Signal()
    asked_for_old_news = Signal(str)  # which day

    def __init__(self):
        super().__init__()
        self.chosen = None  # which goal on the road
        self.chosen_big = None  # and which big goal
        self.view = "progress"  # or any other page
        self.trail = []  # the pages you came from, so that you can go back
        self.reading = 0  # which line of your luck or his life you are reading
        self.at_home = ("bed", "his", "bed")  # what you're looking at in his house
        self.number = 0  # and which page of the story
        self.idea = 0  # which idea for luck you are looking at
        self.section = 0  # and which part of the About page
        self.shop = "treats"  # which one you're in
        self.item = 0  # and what you're looking at
        self.bought = None  # the thing he's asking about
        self.book = None  # and the book you're talking about
        self.your_book = None  # which of your own books is open
        self.life_open = None  # and which line of the note on his wall
        self.is_on_moon = False  # shh
        self.bound_for = None  # where he's walking to in the street: home, or the park
        self.in_park = None  # who he's with in the park, or what he's playing on
        self.park_page = 0  # which page of what that friend has said
        self.chat = ""
        self.from_above = sees_from_above()
        self.new_book = None  # one that isn't on the shelf yet
        self.book_question = 0
        self.present = 0  # which present you are looking at
        self.coins_shown = coins.have()
        self.coin_timer = QTimer(self)
        self.coin_timer.setSingleShot(True)
        self.coin_timer.timeout.connect(self.stop_counting)
        self.month_open = months.this_month()  # in the calendar
        self.calendar_back = False  # is it showing the months behind you?
        self.week_open = week.monday()  # the one you're looking back at
        self.day_open = habits.today()
        self.shown_on = habits.today()  # so we notice when a new day begins
        self.world_place = 0  # where you're looking in his world
        self.world_card = None  # or which postcard, by its day
        self.look_total = 0  # how many pages there are about it
        self.legend = None  # which page of the legend, when it's open
        self.waiting_open = None  # which goal in the calendar
        self.linking = None  # the goal or step that he's asking about
        self.link_next = None  # and the next one, if you just added it
        self.chain_only = None  # the one goal that the tree shows, or None for all
        self.adding = None  # where the box to type in is: which size, under what
        self.folded = set(safe_file.list_in(safe_file.read(FILE), "folded"))
        self.dating = None  # the task you're choosing a day for
        self.after_dating = "week"
        self.after_linking = "goals"  # and where to go when you've answered
        self.habit_names = []
        self.new_names = {}  # habits you're renaming, by their place on the list
        self.habit_timer = QTimer(self)
        self.habit_timer.setSingleShot(True)
        self.habit_timer.timeout.connect(self.keep_habit_names)
        self.letter = None  # whose letter you are reading, and from which day
        self.part = 0  # which page of it
        self.parts = [""]
        self.prompt = random.randrange(len(his_letters.PROMPTS))
        self.writing_day = habits.today()
        self.grab_point = None
        self.scrolled = 0  # how far down a long list you are
        self.field = None  # the box to type in, if this page has one
        self.sure = False  # have you clicked "Delete all of these" once already?
        self.lines = {when: Deck(lines) for when, lines in MAP.items()}
        self.drafts = safe_file.read(FILE).get("half typed") or {}
        self.draft_timer = QTimer(self)
        self.draft_timer.setSingleShot(True)
        self.draft_timer.timeout.connect(self.keep_drafts)

        self.setWindowTitle(f"{about_you.pet_name('Your elephant')}'s map")
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating)
        self.setStyleSheet(STYLE)

        self.here = QLabel()  # the name of the page you're on
        self.here.setStyleSheet("font-weight: bold;")
        self.words = QLabel()
        self.words.setWordWrap(True)
        close = QPushButton("Close")
        close.clicked.connect(self.close)
        top = QHBoxLayout()
        top.addWidget(self.here)
        top.addSpacing(14)
        top.addWidget(self.words, 1)
        self.coin_button = self.bar_button("", lambda: self.look_at("shops"))
        self.coin_button.setFixedHeight(30)
        self.coin_button.setIcon(draw_icon(coin_icon, 18))
        self.coin_button.setIconSize(QSize(18, 18))
        self.coin_button.setToolTip("Go to the shops")
        self.stop_counting()
        top.addWidget(self.coin_button)
        top.addWidget(close)

        self.back = self.bar_button("< Back", self.go_back)
        self.tabs = {}
        self.groups = {}
        bar = QHBoxLayout()
        bar.setSpacing(5)
        bar.addWidget(self.back)
        bar.addSpacing(4)
        for name, pages in GROUPS.items():
            first = next(iter(pages))
            action = lambda view=first: self.look_at(view)  # noqa: E731
            if name == "Day":
                action = self.open_today
            elif name == "Goals":
                action = self.open_tree
            button = self.bar_button(name, action)
            button.setCheckable(True)
            self.groups[name] = button
            bar.addWidget(button)
        bar.addSpacing(8)
        for view, words in TABS.items():
            button = self.bar_button(words, lambda view=view: self.look_at(view))
            button.setObjectName("page")
            button.setCheckable(True)
            button.hide()
            self.tabs[view] = button
            bar.addWidget(button)
        bar.addStretch()
        bar.addWidget(self.bar_button("News", self.asked_for_news.emit))

        self.land = Land()
        self.land.picked_goal.connect(self.choose)
        self.land.picked_moon.connect(self.click_moon)
        self.land.picked_thing.connect(self.open_souvenir)
        self.sky = Sky()
        self.sky.picked_star.connect(self.read_note)
        self.sky.hide()
        self.street = Street()
        self.street.picked_shop.connect(self.go_to_shop)
        self.street.arrived.connect(self.has_arrived)
        self.street.went_in.connect(self.is_inside)
        self.street.hide()
        self.ground = Park()
        self.ground.picked.connect(self.go_to_friend)
        self.ground.arrived.connect(self.has_left_park)
        self.ground.hide()
        self.above = FromAbove()
        self.above.picked.connect(self.go_from_above)
        self.above.arrived.connect(self.has_arrived)
        self.above.went_in.connect(self.is_inside)
        self.above.hide()
        for picture in (self.street, self.ground, self.above):
            picture.button.clicked.connect(self.turn_view)
        self.world = World()
        self.world.picked_place.connect(self.read_place)
        self.world.hide()
        self.days = Days()
        self.days.picked_day.connect(self.go_to_day)
        self.days.hide()
        self.house = House()
        self.house.picked_thing.connect(self.go_to_thing)
        self.stairs = Stairs()
        self.stairs.picked_level.connect(self.open_stair)
        self.stairs.hide()
        self.sky_shown = sun.sky_now()
        self.sun_timer = QTimer(self)  # so that it gets dark while you're looking
        self.sun_timer.timeout.connect(self.follow_the_sun)
        self.sun_timer.start(60_000)
        self.house.hide()

        self.side = QWidget()
        self.side.setFixedSize(LEFT, BELOW)
        self.rows = QVBoxLayout(self.side)
        self.rows.setContentsMargins(0, 0, 0, 0)
        self.rows.setSpacing(0)

        self.page = Page()
        self.earlier = QPushButton("< earlier")
        self.earlier.clicked.connect(lambda: self.leaf(-1))
        self.count = QLabel()
        self.count.setFixedWidth(80)
        self.count.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.later = QPushButton("later >")
        self.later.clicked.connect(lambda: self.leaf(1))
        turning = QHBoxLayout()
        turning.addWidget(self.earlier)
        turning.addStretch()
        turning.addWidget(self.count)
        turning.addStretch()
        turning.addWidget(self.later)
        right = QVBoxLayout()
        right.setSpacing(2)
        self.other = QWidget()  # on the Day page, your habits are here instead
        self.other_rows = QVBoxLayout(self.other)
        self.other_rows.setContentsMargins(0, 0, 0, 0)
        self.other_rows.setSpacing(0)
        self.other.hide()
        right.addWidget(self.page, 1)
        right.addWidget(self.other, 1)
        right.addLayout(turning)

        self.whole = QWidget()  # the tree of goals takes all the room there is
        room = self.land.height() + BELOW - self.stairs.height()
        self.whole.setFixedSize(self.land.width(), room)
        self.whole_rows = QVBoxLayout(self.whole)
        self.whole_rows.setContentsMargins(0, 0, 0, 0)
        self.whole_rows.setSpacing(0)
        self.whole.hide()

        below = QHBoxLayout()
        below.setSpacing(MARGIN)
        below.addWidget(self.side)
        below.addLayout(right, 1)
        self.explains = QLabel()
        self.explains.setStyleSheet("font-size: 11px; color: #a06a00;")
        about_button = QPushButton("About")
        about_button.setObjectName("foot")
        about_button.setFixedHeight(FOOT)
        about_button.clicked.connect(lambda: self.look_at("about"))
        foot = QHBoxLayout()
        foot.addWidget(self.explains, 1)
        foot.addWidget(about_button)

        everything = QVBoxLayout(self)
        everything.setContentsMargins(MARGIN, 8, MARGIN, 8)
        everything.setSpacing(8)
        everything.addLayout(top)
        everything.addLayout(bar)
        everything.addWidget(self.land)
        everything.addWidget(self.sky)
        everything.addWidget(self.street)
        everything.addWidget(self.ground)
        everything.addWidget(self.above)
        everything.addWidget(self.world)
        everything.addWidget(self.days)
        everything.addWidget(self.house)
        everything.addWidget(self.stairs)
        everything.addWidget(self.whole)
        everything.addLayout(below)
        everything.addLayout(foot)
        height = 38 + BAR + self.land.height() + BELOW + FOOT + 6 * 8
        self.setFixedSize(self.land.width() + 2 * MARGIN, height)
        everything.activate()  # now, because letters are cut to fit the page

    def keep_folded(self):
        remember(folded=sorted(tag for tag in self.folded if tag))

    def remember_view(self, from_above):
        remember(**{"from above": from_above})

    def bar_button(self, words, action):
        button = QPushButton(words)
        button.setObjectName("tab")
        button.setFixedHeight(BAR)
        button.clicked.connect(lambda: action())
        return button

    # --- Opening ---

    def appear(self, take_keyboard=True, view=None):
        """Show the map, and act out anything that happened while it was shut."""
        notes = safe_file.read(FILE)
        if not self.isVisible():
            self.trail = []
        elif view and view != self.view:
            self.trail.append(self.where_you_are())
        if view:
            self.view = view
        elif not self.isVisible():
            self.view = "progress"  # start with everything on one page
        if view:
            self.start_reading()
        arrived = goals.welcome()
        self.refresh()
        self.land.put_him_at(notes.get("he is at"))
        self.greet()
        if arrived:
            self.say("month came")

        pages = len(story.pages())
        if not self.isVisible():
            self.number = pages - 1  # where the story opens when you go to it
        if self.view in OWN_PAGES:
            self.show_own_page()
        elif has_news():
            self.turn(pages_seen(), slowly=True)
        else:
            self.turn(pages - 1)

        if not self.isVisible():
            self.show()
            screen = self.screen().availableGeometry()
            self.move(screen.center() - self.rect().center())
        if take_keyboard:
            invite_typing(self)
            self.activateWindow()
        else:
            show_quietly(self)
        going_to = notes.get("going to")
        if going_to and going_to != notes.get("he is at"):
            QTimer.singleShot(700, self, lambda: self.go_to(going_to))

    def show_new_day(self):
        """A new day began while this was open, so show that first. True if so."""
        if not self.is_from_yesterday():
            return False
        self.refresh()
        if self.view in OWN_PAGES:
            self.show_own_page()
        return True

    def event(self, event):
        """The moment you look at it again, it's today."""
        looked = event.type() in (QEvent.Type.Enter, QEvent.Type.WindowActivate)
        if looked and self.shown_on != habits.today():
            QTimer.singleShot(0, self, self.show_new_day)
        return super().event(event)

    def follow_the_sun(self):
        """Once a minute: is it a new day? And has the sky changed?"""
        self.show_new_day()
        if self.sky_shown == sun.sky_now():
            return
        self.sky_shown = sun.sky_now()
        for picture in self.outside_pictures():
            if not picture.isHidden():  # the others are drawn when you open them
                picture.background = picture.draw_background()
                picture.update()

    def outside_pictures(self):
        every = (self.street, self.ground, self.above, self.house, self.stairs)
        return (*every, self.land, self.days, self.world)

    def refresh(self):
        goals.welcome()
        if self.day_open == self.shown_on:
            self.day_open = habits.today()  # a new day has begun, so go along with it
        self.shown_on = habits.today()
        self.goals = goals.on_the_map()
        tags = [goal["id"] for goal in self.goals]
        if self.chosen not in tags:
            unfinished = [goal["id"] for goal in self.goals if not goal.get("done")]
            self.chosen = (unfinished or tags or [None])[0]
        self.show_land()
        self.show_coins()
        self.show_side()

    def show_land(self):
        clues = sum(1 for page in story.pages() if page["kind"] == "clue")
        doors = [luck.kind_of(door) for door in luck.doors_this_month()]
        self.land.show_goals(self.goals, self.chosen, clues, doors)

    def say(self, moment):
        self.words.setText(self.lines[moment].draw())

    def greet(self):
        if self.view in ("planning", *OWN_PAGES):
            self.say(self.view)
        elif self.view == "big":
            self.say("big" if goals.big_goals() else "no big goals")
        else:
            self.say("opens" if self.goals else "no goals")

    def show_own_page(self):
        if self.view in ("day", "chain"):
            return  # there's no page to read
        if self.view == "fresh":
            self.read_fresh()
            return
        if self.view == "home":
            self.open_home()
        elif self.view == "luck":
            self.read_luck(self.reading)
        elif self.view == "ideas":
            self.read_idea(self.idea)
        elif self.view == "write":
            self.read_prompt(self.prompt)
        elif self.view == "question":
            self.read_question()
        elif self.view == "letters" and self.letter:
            self.read_letter(self.letter)
        elif self.view == "letters":
            self.open_letters()
        elif self.view == "shops":
            self.read_item(self.item)
        elif self.view == "presents":
            self.present = 0
            self.read_present(0)
        elif self.view == "why":
            self.read_why()
        elif self.view == "talk":
            self.show_page(self.book_page(self.book), slowly=False)
        elif self.view == "books":
            self.read_your_book(self.your_book)
        elif self.view == "edit book":
            self.read_book_question(self.book_question)
        elif self.view == "about":
            self.read_about(self.section)
        elif self.view in LIFE_PAGES:
            self.read_note()
        elif self.view == "park":
            self.open_park()
        elif self.view == "outside":
            self.read_outside()
        elif self.view in LOOK_PAGES:
            self.read_look(self.reading)
        elif self.view == "world":
            self.open_world()
        elif self.view == "break down":
            title = "Three questions"
            page = {"kind": "help", "title": title, "text": breakdown.QUESTIONS}
            self.show_page(page, slowly=False)
        else:
            self.read_life(self.reading)

    # --- The goals side ---

    def show_side(self):
        self.keep_habit_names()
        for rows in (self.rows, self.other_rows, self.whole_rows):
            while rows.count():
                old = rows.takeAt(0).widget()
                if old is not None:
                    old.hide()
                    old.deleteLater()
        self.sure = False
        self.field = None
        if self.view == "week" and not week.plan():
            self.view = "planning"
        self.show_where_you_are()
        if self.view in NEEDS_A_BIG_GOAL and self.big_goal() is None:
            self.view = "big"
        if self.view == "question" and not (self.his_letter() or {}).get("question"):
            self.view = "letters"
        if self.view == "waiting goal" and self.waiting_goal() is None:
            self.view = "month"
        if self.view == "why" and self.bought_thing() is None:
            self.view = "shops"
        if self.view == "talk" and self.talking_about() is None:
            self.view = "home"
        if self.view == "edit book" and your_books.find(self.your_book) is None:
            self.view = "books"
        if self.view == "edit life" and not goals.life_goals():
            self.view = "life"
        if self.view == "link day" and goals.find(self.dating) is None:
            self.view = self.after_dating
        if self.view == "link" and self.linked_thing() is None:
            self.view = self.after_linking
        if self.view in NEEDS_A_GOAL + ("goals",) and not self.goals:
            self.view = "new goal"
        pages = {
            "progress": self.show_progress,
            "day": self.show_day,
            "link day": self.show_link_day,
            "link": self.show_link,
            "fresh": self.show_fresh,
            "big": self.show_big_goals,
            "one big": self.show_one_big,
            "edit big": self.show_edit_big,
            "break down": self.show_break_down,
            "away": self.show_away,
            "goals": self.show_all_goals,
            "goal": self.show_goal,
            "new goal": self.show_new_goal,
            "step ideas": self.show_step_ideas,
            "edit goal": self.show_edit_goal,
            "life": self.show_life,
            "park": self.show_park,
            "outside": self.show_outside,
            "edit life": self.show_edit_life,
            "sorting": self.show_sorting,
            "habits": self.show_habits,
            "calendar": self.show_calendar,
            "month": self.show_month,
            "look back": self.show_look_back,
            "one week": self.show_one_week,
            "one day": self.show_one_day,
            "waiting goal": self.show_waiting_goal,
            "week": self.show_week,
            "planning": self.show_planning,
            "shops": self.show_shops,
            "presents": self.show_presents,
            "why": self.show_why,
            "talk": self.show_talk,
            "books": self.show_your_books,
            "edit book": self.show_edit_book,
            "luck": self.show_luck,
            "ideas": self.show_ideas,
            "letters": self.show_letters,
            "write": self.show_write,
            "question": self.show_question,
            "him": self.show_him,
            "world": self.show_world,
            "home": self.show_home,
            "about": self.show_about,
        }
        self.show_the_right_picture()
        has_two_lists, is_tree = self.view == "day", self.view == "chain"
        for part in (self.page, self.earlier, self.count, self.later):
            part.setVisible(not has_two_lists and not is_tree)
        self.other.setVisible(has_two_lists)
        self.side.setVisible(not is_tree)
        self.whole.setVisible(is_tree)
        if is_tree:  # it has the whole window, with the same tools
            left, self.rows = self.rows, self.whole_rows
            self.show_chain()
            self.rows = left
        else:
            pages[self.view]()
        for rows in (self.rows, self.other_rows, self.whole_rows):
            for place in range(rows.count()):
                rows.itemAt(place).widget().show()  # now, so nothing flickers
            rows.addStretch()
            rows.activate()

    def show_where_you_are(self):
        """Light up the buttons for this page, name it, and offer a way back."""
        is_asking = self.view.startswith("link")
        page = self.after_linking if is_asking else self.view
        if self.view == "link day" and self.after_dating != "link":
            page = self.after_dating
        now = INSIDE.get(page, page)
        inside = ""
        his_name = shorter(about_you.pet_name())
        self.groups[HIM].setText(his_name.replace("&", "&&"))  # one & underlines
        for name, pages in GROUPS.items():
            is_here = now in pages
            self.groups[name].setChecked(is_here)
            for view in pages:
                self.tabs[view].setVisible(is_here and len(pages) > 1)
                self.tabs[view].setChecked(view == now)
            if is_here:
                inside = his_name if name == HIM else name
        unread = letters.count_new()
        self.tabs["letters"].setText(f"Letters ({unread})" if unread else "Letters")
        place = NAMES.get(self.view) or TABS.get(self.view, "About")
        if self.view == "shops":
            place = SHOPS[self.shop]["name"]
        if self.view == "day":
            when = date.fromisoformat(self.day_open)
            place = f"{when:%A} {when.day} {when:%B}"
        same = not inside or inside == place
        self.here.setText(place if same else f"{inside} > {place}")
        self.back.setEnabled(bool(self.trail) or self.view != "progress")
        self.explains.setText(IN_ONE_LINE.get(self.view, IN_ONE_LINE[now]))
        remember(**{"open at": now if now in self.tabs else "progress"})

    def where_you_are(self):
        return self.view, self.chosen, self.chosen_big

    def go_back(self):
        """The page you were on before. If there isn't one, everything on one page."""
        tags = [goal["id"] for goal in goals.on_the_map()]
        big_tags = [goal["id"] for goal in goals.big_goals()]
        while self.trail:
            view, chosen, chosen_big = self.trail.pop()
            is_gone = (view in NEEDS_A_GOAL and chosen not in tags) or (
                view in NEEDS_A_BIG_GOAL and chosen_big not in big_tags
            )
            if not is_gone:  # you may have put it away since
                self.chosen = chosen
                self.look_at(view, is_back=True, big=chosen_big)
                return
        self.look_at("progress", is_back=True)

    def look_at(self, view, is_back=False, big=None):
        if view == "week" and not week.plan():
            view = "planning"  # there's nothing to show until you've picked some
        is_new = view != self.view or big not in (None, self.chosen_big)
        passing = ("edit", "link", "why", "talk")  # pages that you don't go back to
        is_passing = self.view.startswith(passing)
        if is_new and not is_back and not is_passing:
            self.trail.append(self.where_you_are())
        self.chosen_big = big or self.chosen_big
        had_own_page = self.view in OWN_PAGES
        self.view = view
        if view in SHOP_PAGES:
            self.bound_for = None  # you've changed your mind about where he's going
        self.start_reading()
        self.refresh()
        self.greet()
        if self.view in OWN_PAGES:
            self.show_own_page()
        elif had_own_page and has_news():
            self.turn(pages_seen(), slowly=True)
        elif had_own_page:
            self.turn(self.number)  # back to the story

    def start_reading(self):
        self.reading = 0
        self.scrolled = 0

    def show_page(self, page, slowly):
        """A page that isn't part of the story, so there's nothing to turn."""
        self.page.turn_to(page, slowly)
        place, total = self.place_on_page()
        self.show_place(place, total)
        self.show_side()

    def place_on_page(self):
        """Which thing, door or episode this is, counting from the oldest."""
        if self.view == "home":
            return self.place_in_house()
        if self.view == "ideas":
            return self.idea + 1, len(luck.ideas())
        if self.view == "about":
            return self.section + 1, len(about.SECTIONS)
        if self.view == "shops":
            return self.item + 1, len(self.for_sale())
        if self.view == "presents":
            return self.present + 1, len(self.presents())
        if self.view in ("question", "why", "talk", "outside", "fresh", *LIFE_PAGES):
            return 0, 0
        if self.view == "park":
            return self.place_in_park()
        if self.view == "world":
            return self.place_in_world()
        if self.view in LOOK_PAGES:
            return self.place_in_look()
        if self.view in LETTER_PAGES or self.view == "books":
            return self.part + 1, len(self.parts)
        if self.view == "break down":
            return 0, 0
        total = len(luck.timeline() if self.view == "luck" else life.episodes())
        return total - self.reading, total

    def show_place(self, place, total):
        self.count.setText(f"{place} of {total}" if total else "")
        is_letter = self.view in ("letters", "books")  # turn the pages of one thing
        self.earlier.setText("< page before" if is_letter else "< earlier")
        self.later.setText("next page >" if is_letter else "later >")
        self.earlier.setEnabled(place > 1)
        self.later.setEnabled(place < total)

    def leaf(self, by):
        """One page earlier or later, whatever you are reading."""
        if self.view == "home":
            self.leaf_home(by)
        elif self.view == "luck":
            self.read_luck(self.reading - by)  # these lists have the newest first
        elif self.view == "him":
            self.read_life(self.reading - by)
        elif self.view == "ideas":
            self.read_idea(self.idea + by)
        elif self.view == "shops":
            self.read_item(self.item + by)
        elif self.view == "presents":
            self.read_present(self.present + by)
        elif self.view == "about":
            self.read_about(self.section + by)
        elif self.view == "write":
            self.read_prompt(self.prompt + by)
        elif self.view == "books":
            self.read_your_book(self.your_book, self.part + by)
        elif self.view == "edit book":
            self.read_book_question(self.book_question + by)
        elif self.view in LOOK_PAGES:
            self.leaf_look(by)
        elif self.view == "world":
            self.leaf_world(by)
        elif self.view == "park":
            self.read_park(self.park_page + by)
        elif self.view in LETTER_PAGES:
            self.read_letter(self.letter, self.part + by)
        else:
            self.turn(self.number + by)

    # --- Your luck ---

    def show_luck(self):
        """Doors and good things on one list, in the order they happened."""
        count = len(luck.doors_this_month())
        month = date.fromisoformat(habits.today()).strftime("%B")
        self.add_words(f"{count} {'door' if count == 1 else 'doors'} open in {month}")
        self.add_field(
            "Something good that happened", self.add_good_thing, longest=90
        )
        rows = []
        for number, (kind, day, item) in enumerate(luck.timeline()):
            chosen = number == self.reading
            if kind == "door":
                colour = dares.COLOURS[luck.kind_of(item)]
                when = diary.in_short(day)
                row = Entry(item["dare"], when, chosen, door_icon(colour))
            else:
                when = diary.in_short(day)
                row = Entry(item["text"], when, chosen, star_icon, can_remove=True)
                row.removed.connect(lambda tag=item["id"]: self.forget(tag))
            row.picked.connect(lambda number=number: self.read_luck(number))
            rows.append(row)
        self.add_scroll(rows, 190)
        self.add_buttons(("Flip through ideas >", self.open_ideas), yellow=True)

    def read_luck(self, number):
        self.reading = number
        timeline = luck.timeline()
        if not timeline:
            page = {"kind": "luck", "title": "How this works", "text": HOW_LUCK_WORKS}
            self.show_page(page, slowly=False)
            return
        kind, day, item = timeline[number]
        is_new = kind == "door" and not item.get("seen")
        if kind == "door":
            title = diary.in_full(day)
            text = f"{item['dare']}. You did.\n\n{luck.behind(item)}"
            luck.mark_as_seen()
        else:
            title = diary.in_full(day)
            text = f"{item['text']}\n\n{self.before(item)}"
        self.show_page({"kind": kind, "title": title, "text": text}, slowly=is_new)
        if is_new:
            self.changed.emit()

    def before(self, thing):
        doors = luck.doors_before(thing)
        if not doors:
            return NO_DOORS_BEFORE
        lines = [f"{diary.in_short(door['day'])}: {door['dare']}" for door in doors]
        return "Before that, you'd opened:\n\n" + "\n".join(lines) + LUCK_ENDING

    def add_good_thing(self, text):
        tag = luck.add_good_thing(text)
        if tag:
            self.start_reading()
            self.say("good thing")
            self.land.celebrate()
            self.read_luck(0)
        return tag

    def forget(self, tag):
        luck.remove_good_thing(tag)
        self.start_reading()
        self.read_luck(0)

    # --- Ideas for luck ---

    def open_ideas(self):
        self.idea = 0
        self.look_at("ideas")

    def show_ideas(self):
        """Every idea is a card. Flip through them, or pick one from the list."""
        rows = []
        for number, idea in enumerate(luck.ideas()):
            colour = dares.COLOURS[idea["kind"]]
            side = "for you" if idea["goals"] else ""
            row = Entry(idea["dare"], side, number == self.idea, door_icon(colour))
            row.picked.connect(lambda number=number: self.read_idea(number))
            rows.append(row)
        self.add_scroll(rows, 256)
        self.add_buttons(
            ("Do this one today", self.do_idea_today),
            ("+ this week", self.do_idea_this_week),
            yellow=True,
        )

    def read_idea(self, number):
        ideas = luck.ideas()
        self.idea = min(number, len(ideas) - 1)
        idea = ideas[self.idea]
        text = f"{idea['dare']}.\n\n{dares.WHY[idea['kind']]}"
        title = dares.NAMES[idea["kind"]]
        self.show_page({"kind": "idea", "title": title, "text": text}, slowly=False)

    def do_idea_today(self):
        chosen = luck.choose(luck.ideas()[self.idea]["dare"])
        self.say("idea today" if chosen else "door is open")
        self.changed.emit()

    def do_idea_this_week(self):
        if self.add_loose(luck.ideas()[self.idea]["dare"]):
            self.say("idea this week")

    # --- About ---

    def show_about(self):
        rows = []
        for number, (title, _) in enumerate(about.SECTIONS):
            row = Entry(title, "", number == self.section)
            row.picked.connect(lambda number=number: self.read_about(number))
            rows.append(row)
        self.add_scroll(rows, BELOW - 4)

    def read_about(self, number):
        self.section = number
        title, text = about.SECTIONS[number]
        self.show_page({"kind": "about", "title": title, "text": text}, slowly=False)

    # --- His life ---

    def show_him(self):
        self.add_words("Things that happened to me. I'm fine.")
        rows = []
        episodes = life.episodes()[::-1]  # newest first
        for number, episode in enumerate(episodes):
            when = diary.in_short(episode["day"])
            row = Entry(episode["title"], when, number == self.reading)
            row.picked.connect(lambda number=number: self.read_life(number))
            rows.append(row)
        self.add_scroll(rows, 256)

    def read_life(self, number):
        life.live()  # in case something has happened today
        self.reading = number
        episodes = life.episodes()[::-1]
        if not episodes:
            return
        is_new = number == 0 and life.has_news()
        life.mark_as_seen()
        self.show_page({**episodes[number], "kind": "life"}, slowly=is_new)
        if is_new:
            self.changed.emit()

    def show_week(self):
        steps = week.plan()
        done = sum(1 for step in steps if step.get("done"))
        self.add_total(week.in_words(), done, len(steps))
        skies = WeekSky(look_back.week_from(week.monday()))
        skies.picked.connect(self.open_day)
        self.rows.addWidget(skies)
        rows = [self.heading("Goals for this week. \"day?\" gives one a day")]
        others = [
            step
            for day in range(7)
            for step in goals.tasks_on(look_back.add_days(week.monday(), day))
            if step not in steps
        ]
        in_order = []
        for step in goals.by_day(steps):  # each goal, with its tasks under it
            under = [t for t in week.tasks_for(step["id"]) if t not in in_order + steps]
            others = [task for task in others if task not in under]
            in_order += [step, *({**t, "name": f"   {t['name']}"} for t in under)]
        for step in in_order + others:
            row = Step(step, LEFT - 12)
            row.ticked.connect(self.tick_step)
            row.planned.connect(self.plan_step)
            row.removed.connect(self.pick_for_week)  # out of the week, not gone
            rows.append(row)
        self.add_scroll(rows + self.habit_rows(), 166)
        self.add_buttons(
            ("Change my week", lambda: self.look_at("planning")),
            ("Edit goals", lambda: self.look_at("sorting")),
            ("My habits >", lambda: self.open_week(week.monday())),
        )

    def show_planning(self):
        """Every step you could do, with a box to pick it for this week."""
        self.add_words("What matters this week? Three is plenty.")
        rows = []
        groups = [(goal["name"], goal["steps"]) for goal in self.goals]
        groups.append(("Odds and ends", goals.loose_steps()))
        live = [step["id"] for step in goals.live_steps()]
        for name, steps in groups:
            steps = [s for s in steps if s["id"] in live and not s.get("done")]
            if not steps:
                continue
            rows.append(self.heading(name))
            for step in steps:
                row = Choice(step, LEFT - 12)
                row.ticked.connect(self.pick_for_week)
                row.removed.connect(self.put_away)
                rows.append(row)
        self.add_scroll(rows, 200)
        self.add_field("Or something else this week", self.add_to_week)
        count = len(week.plan())
        buttons = [("My habits >", lambda: self.open_week(week.monday()))]
        if count:
            buttons.insert(0, (f"That's my week ({count})", self.finish_planning))
        self.add_buttons(*buttons, yellow=bool(count))

    def add_to_week(self, name):
        """Something new for this week. Then he asks what it's for, and which day."""
        tag = self.add_loose(name)
        if tag and chain.choices("week", but=tag):
            self.ask_what_for(tag, then="planning")
        elif tag:
            self.ask_which_day(tag, then="planning")
        return tag

    def add_scroll(self, rows, height, wide=False):
        """A list that can be longer than the space it has."""
        width = self.whole.width() if wide else LEFT
        area = scroll(rows, width, height, lambda: self.scrolled, self.remember_scroll)
        self.rows.addWidget(area)

    def remember_scroll(self, value):
        self.scrolled = value

    def add_total(self, words, done, total):
        self.rows.addWidget(Progress(words, done, total, can_click=False))

    def add_buttons(self, *buttons, yellow=False):
        """A row of buttons. Each one has its words, and what it does.

        If it's yellow, the first button is the one you probably want.
        """
        if not buttons:
            return
        row = QWidget()
        line = QHBoxLayout(row)
        line.setContentsMargins(0, 2, 0, 2)
        line.setSpacing(4)
        for place, (words, action) in enumerate(buttons):
            button = QPushButton(words)
            button.setObjectName("tab")
            button.clicked.connect(lambda _, action=action: action())
            if yellow and place == 0:
                button.setProperty("yellow", True)
            line.addWidget(button)
        line.addStretch()
        self.rows.addWidget(row)

    def heading(self, words):
        label = QLabel(words)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setStyleSheet("color: #a06a00; padding: 4px 2px 0 2px;")
        label.setFixedSize(LEFT - 12, 24)
        return label

    def add_title(self, name):
        """One line, however long the name is. Hover over it to read it all."""
        self.add_words(elided(self, TITLE_FONT, name, LEFT - 8))
        self.rows.itemAt(self.rows.count() - 1).widget().setToolTip(name)

    def add_words(self, text):
        label = QLabel(text)
        label.setTextFormat(Qt.TextFormat.PlainText)
        label.setWordWrap(True)
        label.setFixedWidth(LEFT)
        label.setContentsMargins(2, 2, 0, 5)
        self.rows.addWidget(label)

    def add_field(self, example, action, longest=60, box=""):
        """A box to type in, with a button to add it. Return adds it too.

        "box" is its own name, for a page that has two of them.
        """
        self.rows.addWidget(self.make_field(example, action, longest, box))

    def make_field(self, example, action, longest=60, box=""):
        name = f"{self.draft_name()} {box}".strip()
        field = QLineEdit(self.drafts.get(name, ""))
        field.setPlaceholderText(example)
        field.setMaxLength(longest)
        field.setFixedHeight(32)
        field.textEdited.connect(lambda text: self.write_draft(name, text))

        def add():
            text = field.text()
            self.write_draft(name, "")  # first, because the page is about to change
            if text.strip() and not action(" ".join(text.split())):
                self.write_draft(name, text)  # there was no room, so keep your words

        field.returnPressed.connect(add)
        button = QPushButton("Add")
        button.setObjectName("tab")
        button.clicked.connect(add)
        row = QWidget()
        row.setFixedWidth(LEFT - 8)
        line = QHBoxLayout(row)
        line.setContentsMargins(0, 2, 0, 2)
        line.setSpacing(8)
        line.addWidget(field, 1)
        line.addWidget(button)
        if self.field is None or (field.text() and not self.field.text()):
            self.field = field  # the first one, unless you were typing in this one
            QTimer.singleShot(0, field, field.setFocus)
        return row

    # --- What you can do ---

    def choose(self, tag):
        if self.view == "goal" and tag != self.chosen:
            self.trail.append(self.where_you_are())
        self.chosen = tag
        self.look_at("goal")

    def start_new_goal(self):
        self.look_at("new goal")

    def tell_the_others(self):
        self.changed.emit()

    def add_goal(self, name, big=None):
        tag = goals.add_goal(name, big)
        if tag:
            self.goals = goals.on_the_map()
            self.show_land()
            self.choose(tag)
            self.say("new goal")
        elif name:
            self.say("map is full")
        return tag

    def add_step(self, name):
        tag = goals.add_step(self.chosen, name)
        if tag:
            self.refresh()
            self.say("new step")
        return tag

    def plan_step(self, tag):
        """You clicked its day, or the place where a day could be."""
        self.ask_which_day(tag)

    def pick_for_week(self, tag):
        if not week.pick(tag):
            self.say("week is full")
            return
        self.refresh()
        self.changed.emit()

    def add_loose(self, name):
        if name and len(week.plan()) >= week.MOST:
            self.say("week is full")
            return None
        tag = goals.add_loose(name)
        if tag:
            self.pick_for_week(tag)
        return tag

    def finish_planning(self):
        self.look_at("week")
        self.say("week planned")

    def tick_step(self, tag):
        if self.show_new_day():
            return  # you clicked yesterday's page, and nothing on it should change
        moment, found_page = coins.finish_step(tag)
        if moment == "undone":
            self.say("undone")
            self.refresh()
        else:
            self.reward(tag, found_page, moment)
            self.finished.emit(moment)
        self.changed.emit()

    def tick_goal(self, tag):
        if goals.tick(tag):
            coins.pay(f"goal {tag}", coins.GOAL)
            self.reward(tag, story.for_goal(tag), "goal done")
        else:
            self.say("undone")
            self.refresh()
        self.changed.emit()

    def reward(self, tag, found_page, moment):
        """He walks there, the fog lifts, and the story moves on."""
        self.refresh()
        self.say(moment)
        self.go_to(tag)
        if found_page:
            self.turn(pages_seen(), slowly=True)  # the first one you haven't read

    def go_to(self, tag):
        pictures = {"day": self.days, "chain": self.stairs}
        pictures.get(self.view, self.land).celebrate()
        if not self.land.has_spot(tag):
            return  # odds and ends aren't on the road
        self.land.walk_to(tag)
        remember(**{"he is at": tag, "going to": tag})

    # --- The story side ---

    def has_page_waiting(self):
        return has_news()

    def turn(self, number, slowly=False):
        pages = story.pages()
        if not pages or self.view in ("day", "chain"):  # nowhere to read it there
            return
        self.number = max(0, min(number, len(pages) - 1))
        self.page.turn_to(pages[self.number], slowly)
        self.show_place(self.number + 1, len(pages))
        if self.number + 1 > pages_seen():
            remember(**{"pages seen": self.number + 1})

    # --- Half-typed words ---

    def draft_name(self):
        """Which box this is, so that its words come back to the right one."""
        chosen = {"goal": self.chosen, "step ideas": self.chosen}
        if self.view in NEEDS_A_BIG_GOAL:
            return f"{self.view} {self.chosen_big}"
        chosen["month"] = self.month_open
        chosen["waiting goal"] = self.waiting_open
        chosen["why"] = self.bought
        chosen["talk"] = self.book
        return f"{self.view} {chosen.get(self.view, '')}".strip()

    def write_draft(self, name, text):
        """Hold on to what's in a box, even if you never press Add."""
        self.drafts.pop(name, None)
        if text.strip():
            self.drafts[name] = text
        self.draft_timer.start(WAIT)

    def keep_drafts(self):
        remember(**{"half typed": self.drafts})

    # --- Closing and dragging ---

    def closeEvent(self, event):
        self.keep_drafts()
        self.keep_habit_names()
        remember(**{"open at": None})
        give_back_focus(app_in_use())
        self.closed.emit()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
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
