import math
import random
import sys
from datetime import date, timedelta

from PySide6.QtCore import QLockFile, QPoint, Qt, QTimer
from PySide6.QtGui import QFont, QPainter
from PySide6.QtWidgets import QApplication, QMenu, QWidget

import about_you
import adventure
import bedtime
import clock_words
import coins
import copies
import diary
import doorbell
import goals
import habits
import letters
import life
import login
import look_back
import luck
import map_window
import months
import news
import reading
import safe_file
import story
import things_art
import timeline
import week
import world
from book_art import open_book
from book_things import BOOKS as SHOP_BOOKS
from bubble import Bubble
from company import Sitting
from deck import Deck
from fireworks import Fireworks
from habit_list import HabitList
from lines import (
    ABOUT_YOU,
    ALL_DONE,
    ASK_ABOUT_LUCK,
    BOOK_NEWS,
    ASK_ABOUT_WEEK,
    ASK_FOR_TASK,
    ASK_FOR_HABIT,
    AWAY,
    BOOKS,
    COMPANY,
    DAY,
    DAY_DONE,
    DOOR_OPENED,
    DOOR_SWAPPED,
    FACTS,
    FIRST_GOODBYE,
    FIRST_MEETING,
    FOUND,
    FOUND_PAGE,
    FREE_DAY,
    GIFT_WAITING,
    GOODBYE,
    HAVE_HABIT,
    HE_HAS_NEWS,
    HEAR_ABOUT_IT,
    HOME_AGAIN,
    LETTER_CAME,
    LINES,
    LIST_OPENS,
    MONTH_CAME,
    NEW_BIG_GOALS,
    NEW_HOUSE,
    NEW_BUTTONS,
    NEW_CALENDAR,
    NEW_HABIT,
    NEW_LETTERS,
    NEW_LOOK_BACK,
    NEW_LUCK,
    NEW_MAP,
    NEW_PROGRESS,
    NEW_SHOPS,
    NEW_TASK,
    NEW_WEEK,
    NEW_PARK,
    NEW_VIEW,
    NEW_WORLD,
    NEW_YEAR,
    NEWS_IS_HERE,
    NOT_TODAY,
    ON_THE_MOVE,
    OPEN_GIFT,
    OPEN_LETTER,
    PICK_TODAY,
    PLAN_WEEK,
    READ_NEWS,
    SEE_CARD,
    SEE_DOOR,
    SEE_GIFT,
    SEE_HIM,
    SEE_LETTER,
    SEE_LIST,
    SEE_MONTH,
    SEE_PLACE,
    SEE_SHELF,
    SIGN_SAYS,
    STEP_DONE,
    TELL_ME,
    THREE_IS_PLENTY,
    TIME_FOR_TASK,
    TICKED,
    UNTICKED,
    WHAT_FOR,
    WEEK_IS_FULL,
    WEEK,
    WEEK_DONE,
    WRITE_IT_DOWN,
)
from mac_desktop import (
    app_in_use,
    bring_to_front,
    give_back_focus,
    hide_dock_icon,
    send_to_desktop,
    someone_is_here,
)
from meeting import Meeting
from news_window import NewsWindow
from pixels import INK, WEARING, draw_elephant, draw_paper, draw_thing
from shop_art import COIN

GRID = 32  # the drawing is 32 pixels wide and tall
SCALE = 2  # each pixel is drawn 2 times bigger
COIN_FONT = QFont("Menlo", 11)
BOOK_SPOT = (8, 21)  # in his lap, counted from the left and the top
SMALL_SHOW, BIG_SHOW = 3, 7  # how many fireworks
COINS_STAY = 2500  # milliseconds that "+5" stays over his head

# How long each drawing stays up, in milliseconds (1000 = one second)
HOLD = {
    "stand": 900,
    "breathe": 900,
    "blink": 150,
    "ear": 250,
    "sit": 900,
    "sit breathe": 900,
    "sit blink": 150,
    "nap 1": 1400,
    "nap 2": 1400,
    "carried 1": 200,
    "carried 2": 200,
    "work 1": 2200,
    "work 2": 1600,
    "sign": 60_000,
}

# The main picture for each mood
MAIN_PICTURE = {
    "standing": "stand",
    "sitting": "sit",
    "napping": "nap 1",
    "carried": "carried 1",
    "working": "work 1",
    "away": "sign",
}

# The little movements in each mood. A bigger number means more often.
FIDGETS = {
    "standing": {"breathe": 6, "blink": 3, "ear": 1},
    "sitting": {"sit breathe": 6, "sit blink": 2},
    "napping": {"nap 2": 1},
    "carried": {"carried 2": 1},
    "working": {"work 2": 1},
    "away": {"sign": 1},
}

# How many fidgets before it changes mood: at least, at most
PATIENCE = {"standing": (3, 8), "sitting": (5, 12), "napping": (8, 16)}

# Which moods can follow each mood. A bigger number means more likely.
NEXT_MOODS = {
    "standing": {"walking": 3, "sitting": 1},
    "walking": {"standing": 1},
    "sitting": {"standing": 2, "napping": 1},
    "napping": {"sitting": 1},
}

# Walking
WALK = ["stand", "step 2", "stand", "step 1"]  # counted down, so it ends on "stand"
WALK_HOLD = 140  # milliseconds between steps
STRIDE = 3  # how far each step moves it across the screen
PATCH = 150  # how far it will wander from where you put it

# Talking
MINUTE = 60 * 1000
PERSONAL_EVERY = 4  # every fourth remark is about you
LIFE_EVERY = 3  # and every third is about him
REMARK_GAP = (8, 12)  # minutes between remarks: at least, at most
FIRST_FACT = 15  # minutes before the first fact
FACT_GAP = 120  # minutes between facts
BOOK_EVERY = 4  # every fourth fact is a book

# Stepping forward with something to show you
BETWEEN_VISITS = 45  # minutes, so that he never brings two things at once
STORY_TIME = 13  # his own news waits until 1 PM. The world gets the morning.
ASKS_FROM = 3  # he asks about good things from Thursday. Monday is 0.

# Remembering
AWAY_AFTER = 10  # a gap longer than this many minutes means you were away

# When you click "Find my elephant"
VISIT = 10_000  # how long it stays in front of your windows (1000 is one second)

# Three happy hops when every habit is ticked: how high it is at each moment
HOPS = [4, 8, 10, 8, 4, 0] * 3

# "Sit with me"
LAST_WORD = 20_000  # how long its bubble stays when time is up, so you don't miss it

# Adventures
WAVE = 9_000  # how long he says goodbye for, before he walks off
HURRY = 6  # how far each step takes him on his way out, and back
HURRY_HOLD = 80  # milliseconds between those steps

RIGHT = 1
LEFT = -1


def pick(options):
    """Choose one at random. Bigger numbers are chosen more often."""
    return random.choices(list(options), weights=options.values())[0]


class Elephant(QWidget):
    def __init__(self):
        super().__init__()
        self.facing = RIGHT
        self.steps_left = 0
        self.home_x = None  # the middle of its patch
        self.grab_point = None
        self.picked_up = False
        self.height_now = 0  # how far off the ground it is, in the middle of a hop
        self.hops_left = []
        self.in_front = False
        self.sitting = None  # the stretch of work you are doing together
        self.away = False  # on an adventure, with a sign in his place
        self.has_bag = False
        self.trip = None  # while he walks off or back: where to, and what's next
        self.setFixedSize(GRID * SCALE, GRID * SCALE)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.timeout.connect(self.next_picture)
        self.change_mood("standing")

        # A joke book with one shuffled pile for each kind of moment
        self.gets_up = None  # when you send him to bed, this is when he wakes up
        self.lines = {moment: Deck(lines) for moment, lines in LINES.items()}
        self.away_lines = {length: Deck(lines) for length, lines in AWAY.items()}
        self.found_lines = Deck(FOUND)
        self.personal_lines = Deck(ABOUT_YOU)
        self.remarks_made = 0
        self.meeting = None  # the window where you introduce yourselves
        copies.make()  # before anything has a chance to change
        self.answers = about_you.read()
        coins.begin()
        world.begin()
        coins.get_dressed()
        self.book_in_hand = None  # a picture, when he is in the middle of one
        self.pick_up_book()
        self.coins_earned = 0  # shown over his head for a moment
        self.coin_timer = QTimer(self)
        self.coin_timer.setSingleShot(True)
        self.coin_timer.timeout.connect(self.put_coins_away)
        self.last_words = None
        self.bubble = Bubble()

        self.list_lines = {when: Deck(lines) for when, lines in LIST_OPENS.items()}
        self.tick_lines = {word: Deck(lines) for word, lines in TICKED.items()}
        self.untick_lines = Deck(UNTICKED)
        self.all_done_lines = Deck(ALL_DONE)
        self.week_lines = {days: Deck(lines) for days, lines in WEEK.items()}
        self.day_lines = {amount: Deck(lines) for amount, lines in DAY.items()}
        self.habit_list = HabitList()
        self.habit_list.asked_for_week.connect(self.show_week)
        self.habit_list.asked_for_day.connect(self.open_day)
        self.habit_list.asked_for_today.connect(self.open_list)
        self.habit_list.picked_day.connect(self.show_day)
        self.habit_list.picked.connect(self.tick_habit)
        self.habit_list.asked_for_habits.connect(self.meet)
        self.habit_list.asked_for_world.connect(self.open_world)
        self.habit_list.asked_to_add.connect(self.ask_for_task)
        self.habit_list.add_task.connect(self.add_task)
        self.habit_list.drop_task.connect(self.drop_task)
        self.habit_list.asked_to_add_habit.connect(self.ask_for_habit)
        self.habit_list.add_habit.connect(self.add_habit)
        self.habit_list.ticked_free.connect(self.tick_free_day)
        self.habit_list.picked_home.connect(self.pick_home)
        self.habit_list.picked_week.connect(self.pick_for_week)
        self.asking = None  # the new task or habit that he's asking about
        self.fireworks = Fireworks()
        self.habit_list.asked_to_edit.connect(self.edit_habits)
        self.habit_list.asked_to_look_back.connect(self.look_back)
        self.habit_list.closed.connect(self.finish_list)

        self.map = None  # made when you first open it
        self.step_lines = {
            "step done": Deck(STEP_DONE),
            "day done": Deck(DAY_DONE),
            "week done": Deck(WEEK_DONE),
        }
        self.new_task_lines = Deck(NEW_TASK)
        self.new_habit_lines = Deck(NEW_HABIT)
        self.free_lines = Deck(FREE_DAY)
        self.week_questions = Deck(ASK_ABOUT_WEEK)
        self.habit_list.asked_for_plan.connect(self.open_plan)
        self.habit_list.asked_for_shelf.connect(self.open_house)
        self.goodbyes = Deck(GOODBYE)
        self.sign_lines = Deck(SIGN_SAYS)
        self.home_lines = Deck(HOME_AGAIN)
        self.habit_list.asked_for_map.connect(self.open_map)
        self.habit_list.picked_step.connect(self.tick_step)

        self.news_window = None  # made when you first open it
        self.news_lines = Deck(NEWS_IS_HERE)
        self.paper_round = news.PaperRound()
        self.paper_round.came_back.connect(self.refresh_news)
        self.habit_list.asked_for_news.connect(self.open_news)

        self.times_said = set()  # the tasks that he has already spoken up about
        self.time_lines = Deck(TIME_FOR_TASK)
        self.last_visit = None  # when he last stepped forward to show you something
        self.last_small_talk = None
        self.door_lines = Deck(DOOR_OPENED)
        self.swap_lines = Deck(DOOR_SWAPPED)
        self.own_news_lines = Deck(HE_HAS_NEWS)
        self.letter_lines = Deck(LETTER_CAME)
        self.gift_lines = Deck(GIFT_WAITING)
        self.book_lines = Deck(BOOK_NEWS)
        self.habit_list.asked_for_gifts.connect(self.open_gifts)
        self.luck_questions = Deck(ASK_ABOUT_LUCK)
        self.habit_list.ticked_brave.connect(self.tick_brave_thing)
        self.habit_list.swapped_brave.connect(self.swap_brave_thing)
        self.habit_list.asked_for_door.connect(self.open_luck)
        self.habit_list.asked_for_letters.connect(self.open_letters)
        self.habit_list.asked_for_him.connect(self.open_his_life)

        self.company_lines = {when: Deck(lines) for when, lines in COMPANY.items()}
        self.habit_list.asked_for_company.connect(self.ask_about_work)
        self.habit_list.start_company.connect(self.start_sitting)
        self.habit_list.stop_company.connect(self.stop_sitting)
        self.sitting_timer = QTimer(self)
        self.sitting_timer.timeout.connect(self.check_sitting)

        self.tap_timer = QTimer(self)  # waits to see if a second tap is coming
        self.tap_timer.setSingleShot(True)
        self.tap_timer.timeout.connect(self.answer_tap)
        self.hop_timer = QTimer(self)
        self.hop_timer.timeout.connect(self.hop)

        self.remark_timer = QTimer(self)
        self.remark_timer.setSingleShot(True)
        self.remark_timer.timeout.connect(self.make_remark)
        self.remark_timer.start(random.randint(*REMARK_GAP) * MINUTE)

        self.fact_timer = QTimer(self)
        self.fact_timer.setSingleShot(True)
        self.fact_timer.timeout.connect(self.share_fact)

        self.visit_timer = QTimer(self)
        self.visit_timer.setSingleShot(True)
        self.visit_timer.timeout.connect(self.go_back)

        self.remember()
        if adventure.is_away():
            self.put_up_sign()
        self.diary_timer = QTimer(self)
        self.diary_timer.timeout.connect(self.every_minute)
        self.diary_timer.start(MINUTE)

    # --- Remembering ---

    def remember(self):
        """Read the diary and pick up where we left off."""
        notes = diary.read()
        self.first_met = notes.get("first met") or diary.now().isoformat()
        self.last_entry = notes.get("last entry")
        self.asked_week = notes.get("asked about week")
        self.facts = Deck(FACTS, safe_file.list_in(notes, "facts told"))
        self.books = Deck(BOOKS, safe_file.list_in(notes, "books told"))
        told = notes.get("times told")
        self.times_told = told if isinstance(told, int) else 0

        spot = safe_file.list_in(notes, "spot")
        if on_a_screen(spot):
            self.move(*spot)
            self.home_x = self.x()

        # Keep facts at a steady pace, even if you close and open it often
        wait = diary.minutes_until(notes.get("next fact"))
        self.plan_fact(min(max(FIRST_FACT, wait), FACT_GAP))

    def spot(self):
        """Where he lives, even if he is in the middle of a hop or a trip."""
        if self.trip:
            return [self.home_x, self.y()]
        return [self.x(), self.y() + self.height_now]

    def write_diary(self):
        self.last_entry = diary.now().isoformat()
        diary.write(
            {
                "first met": self.first_met,
                "last entry": self.last_entry,
                "spot": self.spot(),
                "facts told": self.facts.names_seen(),
                "books told": self.books.names_seen(),
                "times told": self.times_told,
                "next fact": self.next_fact,
                "asked about week": self.asked_week,
            }
        )

    def every_minute(self):
        if not someone_is_here():
            return  # no entries while you're away, so the gap shows how long
        if self.habit_list.isVisible() and self.list_day != habits.today():
            self.open_list()  # a new day has started: a fresh list
        if self.map is not None and self.map.is_from_yesterday():
            self.refresh_map()
        copies.make()
        self.pick_up_book()
        away = diary.minutes_since(self.last_entry)
        self.write_diary()
        if away is not None and away >= AWAY_AFTER and not self.is_occupied():
            if not self.is_in_bed() or diary.now() >= self.gets_up:
                self.welcome_back(away)
        else:
            self.think_about_getting_up()
            self.think_about_the_time()
            self.think_about_month()
            self.think_about_adventure()
            self.think_about_news()
            self.think_about_visiting()

    def is_occupied(self):
        return bool(self.sitting or self.away or self.trip)

    def greet(self):
        """Say hello, if there is a reason to. Returns True if it spoke."""
        away = diary.minutes_since(self.last_entry)
        self.write_diary()
        if self.away:
            return False  # there's only a sign here
        if away is None:
            self.say(FIRST_MEETING)
        elif away >= 2:
            self.welcome_back(away)
        else:
            return False
        return True

    def welcome_back(self, minutes):
        if minutes < 60:
            length = "minutes"
        elif minutes < 24 * 60:
            length = "hours"
        elif minutes < 7 * 24 * 60:
            length = "days"
        else:
            length = "weeks"
        time = diary.in_words(minutes)
        line = self.away_lines[length].draw()
        self.change_mood("standing")
        self.say(line.format(time=time, Time=time[0].upper() + time[1:]))

    # --- Being found ---

    def come_here(self):
        """Hop in front of your windows for a moment."""
        if self.grab_point is not None or self.trip:
            return  # you're holding it, so you have found it
        if not on_a_screen([self.x(), self.y()]):
            middle = QApplication.primaryScreen().availableGeometry().center()
            self.move(middle - self.rect().center())
            self.home_x = self.x()

        self.step_forward()
        if self.habit_list.isVisible():
            bring_to_front(self.habit_list)
            return
        if self.away:
            self.read_sign()
            return
        if self.sitting:
            self.say_time_left()
            return
        self.change_mood("standing")
        if not self.greet():
            self.say(self.found_lines.draw())

    def step_forward(self):
        self.in_front = True
        bring_to_front(self)
        self.visit_timer.start(VISIT)

    def go_back(self):
        """Return behind the windows, once you have finished with it."""
        talking = self.bubble.isVisible() or self.habit_list.isVisible()
        if self.grab_point is not None or talking or self.sitting or self.trip:
            self.visit_timer.start(1000)
            return
        self.in_front = False
        send_to_desktop(self)

    # --- Getting to know you ---

    def meet(self):
        """Open the introductions, or bring them forward if they are open."""
        if self.habit_list.isVisible():
            self.habit_list.close()
        if self.meeting is None:
            self.meeting = Meeting()
            self.meeting.finished.connect(self.finish_meeting)
            self.meeting.appear()
        else:
            self.meeting.come_forward()

    def finish_meeting(self):
        self.meeting.deleteLater()
        self.meeting = None
        self.answers = about_you.read()
        if not goals.start_life(self.answers.get("goals") or []):
            goals.match_life(self.answers.get("goals") or [])
        QTimer.singleShot(1000, self.show_new_map)

    # --- Your habits ---

    def open_list(self):
        """Get today's list out, and sit beside it."""
        if self.trip:
            self.say(ON_THE_MOVE)  # he's on his way out, or back
            return
        self.bubble.hide()
        self.list_day = habits.today()
        all_habits = self.answers.get("habits") or []
        done = habits.done_on(self.list_day)
        ticked = [habit for habit in all_habits if habit in done]
        if not all_habits:
            when = "no habits"
        elif not ticked:
            when = "none yet"
        elif len(ticked) < len(all_habits):
            when = "some"
        else:
            when = "all"
        words = self.list_lines[when].draw()
        self.show_today(words)
        self.step_forward()
        self.habit_list.open_beside(self)
        self.change_mood("sitting")

    def show_today(self, words):
        """Fill in the list: steps from your map first, then your habits."""
        self.habit_list.show_today(
            words,
            self.answers.get("habits") or [],
            habits.done_on(self.list_day),
            steps=goals.for_today(),
            links=self.links_for_today(),
            has_company=self.sitting is not None,
            brave=luck.for_today(),
        )

    def links_for_today(self):
        """What he'd like to point out, if anything."""
        links = {}
        if map_window.has_news():
            links["found"] = FOUND_PAGE
        if world.has_new_place():
            links["world"] = SEE_PLACE
        elif world.has_new_card():
            links["world"] = SEE_CARD
        if coins.has_gift():
            links["gift"] = SEE_GIFT
        if letters.has_new():
            links["letter"] = SEE_LETTER
        if luck.has_new_door():
            links["door"] = SEE_DOOR
        if life.has_news():
            links["him"] = SEE_HIM
        waiting = [step for step in week.plan() if not step.get("done")]
        if not week.plan():
            links["plan"] = PLAN_WEEK
        elif waiting and not goals.for_today() and not world.is_free():
            links["plan"] = PICK_TODAY
        if world.is_free():
            links["free"] = True
        if adventure.has_something_new():
            links["shelf"] = SEE_SHELF
        if self.away:
            links["away"] = True
        return links

    def tick_habit(self, habit):
        if self.list_day != habits.today():
            self.open_list()  # a new day has just started, so show it first
            return
        words = self.mark_habit(habit)
        self.show_today(words)
        self.habit_list.stay_beside(self)
        self.refresh_map()

    def tick_habit_on_map(self, habit):
        words = self.mark_habit(habit)
        self.refresh_map()
        self.map.words.setText(words)
        self.refresh_list()

    def tick_habit_late(self, habit):
        """One from yesterday, on yesterday's own page. It pays just the same."""
        day = habits.yesterday()
        words = self.mark_habit(habit, day, look_back.habits_on(day))
        self.refresh_map()
        self.map.words.setText(words)
        self.refresh_list()

    def mark_habit(self, habit, day=None, all_habits=None):
        """Tick it, or untick it. Returns what he says about it."""
        day = day or habits.today()
        all_habits = all_habits or self.answers.get("habits") or []
        ticked = habits.tick(habit, all_habits, day)
        done = habits.done_on(day)
        if ticked:
            story.for_habit(habit, day)
            world.after_habit(day)
            self.earn(lambda: coins.pay_for_habits(day))
        if not ticked:
            return self.untick_lines.draw()
        if set(all_habits) <= set(done):
            self.start_hopping()
            self.fireworks.go_off(self, SMALL_SHOW)
            return self.all_done_lines.draw()
        return self.line_for(habit)

    def tick_step(self, tag):
        """You finished a step from your map, on today's list."""
        moment, _ = self.earn(lambda: coins.finish_step(tag))
        if moment == "undone":
            words = self.untick_lines.draw()
        else:
            words = self.step_lines[moment].draw()
            if not goals.is_loose(tag):
                map_window.remember(**{"going to": tag})
            self.start_hopping()
            self.light_fireworks(moment)
        self.show_today(words)
        self.habit_list.stay_beside(self)
        self.refresh_map()

    def light_fireworks(self, moment):
        """One for a step, and a big show when it finished something bigger."""
        self.fireworks.go_off(self, 1 if moment == "step done" else BIG_SHOW)

    def ask_for_task(self):
        self.habit_list.show_adding(ASK_FOR_TASK, goals.for_today())
        self.habit_list.stay_beside(self)

    def add_task(self, name):
        """Something for today that you thought of just now."""
        tag = goals.add_loose(name)
        goals.plan_for_today(tag)
        self.asking = ("task", tag)
        self.ask_what_for(self.new_task_lines.draw())
        self.refresh_map()

    def ask_for_habit(self):
        self.habit_list.show_adding_habit(ASK_FOR_HABIT)
        self.habit_list.stay_beside(self)

    def add_habit(self, name):
        """Something for every day."""
        if not habits.add(name):
            self.show_today(HAVE_HABIT)
            self.habit_list.stay_beside(self)
            return
        self.answers["habits"] = about_you.read().get("habits") or []
        self.asking = ("habit", name)
        self.ask_what_for(self.new_habit_lines.draw())
        self.refresh_map()

    def ask_what_for(self, words=None):
        """Which goals is it for? If you have no goals, there's nothing to ask."""
        what, tag = self.asking
        if what == "habit":
            homes = week.habit_homes(tag)
            groups = [("This week", week.choices(homes))]
            chosen = [goal["id"] for goal in homes]
        elif not week.is_goal(tag):
            homes = week.homes_of(goals.find(tag))
            groups = [("This week", week.choices(homes, but=tag))]
            chosen = [goal["id"] for goal in homes]
        else:
            groups = [("This month", goals.open_goals())]
            chosen = goals.homes_of(tag)
        in_week = None
        if what == "task" and week.plan():
            in_week = week.is_goal(tag)
        if in_week is None and not any(choices for _, choices in groups):
            self.show_today(words)
        else:
            words = f"{words} {WHAT_FOR}" if words else WHAT_FOR
            self.habit_list.show_asking(words, groups, chosen, in_week)
        self.habit_list.stay_beside(self)

    def pick_home(self, goal):
        """Tick a goal that it's for, or untick it. Three is plenty."""
        what, tag = self.asking
        if what == "habit":
            chosen = [home["id"] for home in week.habit_homes(tag)]
            save = goals.set_habit_homes
        elif not week.is_goal(tag):
            chosen = [home["id"] for home in week.homes_of(goals.find(tag))]
            save = goals.set_helps
        else:
            chosen, save = goals.homes_of(tag), goals.set_homes
        if goal in chosen:
            chosen.remove(goal)
        elif len(chosen) >= goals.MOST_LINKS:
            self.ask_what_for(THREE_IS_PLENTY)
            return
        else:
            chosen.append(goal)
        save(tag, chosen)
        self.ask_what_for()
        self.refresh_map()

    def pick_for_week(self):
        has_room = week.pick(self.asking[1])
        self.ask_what_for(None if has_room else WEEK_IS_FULL)
        self.refresh_map()

    def tick_free_day(self):
        """Some days have no tasks, and that's fine."""
        is_free = world.tick_free()
        self.show_today((self.free_lines if is_free else self.untick_lines).draw())
        self.habit_list.stay_beside(self)
        self.refresh_map()

    def drop_task(self, tag):
        """Off today's list, but still in your week or your odds and ends."""
        goals.plan_for_today(tag)
        self.show_today(NOT_TODAY)
        self.habit_list.stay_beside(self)
        self.refresh_map()

    def tick_brave_thing(self):
        if self.list_day != habits.today():
            self.open_list()  # a new day has just started, so show it first
            return
        if luck.tick():
            tag = f"brave {self.list_day}"
            self.earn(lambda: coins.pay(tag, coins.BRAVE_THING))
            words = self.door_lines.draw()
            self.start_hopping()
        else:
            words = self.untick_lines.draw()
        self.show_today(words)
        self.habit_list.stay_beside(self)
        self.refresh_map()

    def earn(self, finish):
        """Do something that may earn coins, and show how many over his head."""
        before = coins.have()
        result = finish()
        self.coins_earned = coins.have() - before
        if self.coins_earned:
            self.coin_timer.start(COINS_STAY)
            self.update()
        return result

    def put_coins_away(self):
        self.coins_earned = 0
        self.update()

    def swap_brave_thing(self):
        luck.swap()
        self.show_today(self.swap_lines.draw())
        self.habit_list.stay_beside(self)

    def line_for(self, habit):
        for word, deck in self.tick_lines.items():
            if word in habit.lower():
                return deck.draw()
        return self.tick_lines["anything"].draw()

    def show_week(self):
        week = habits.last_seven_days()
        days = sum(1 for day in week if day["done"])
        if days == 0:
            amount = "0 days"
        elif days <= 2:
            amount = "1 to 2 days"
        elif days <= 5:
            amount = "3 to 5 days"
        else:
            amount = "6 to 7 days"
        self.habit_list.show_week(self.week_lines[amount].draw(), week)
        self.habit_list.stay_beside(self)

    def show_day(self, chosen):
        week = habits.last_seven_days()
        done, total = 0, 0
        for day in week:
            if day["day"] == chosen:
                done, total = len(day["done"]), day["total"]
        if done == 0:
            amount = "nothing"
        elif done < total:
            amount = "some"
        else:
            amount = "all"
        name = date.fromisoformat(chosen).strftime("%A")  # such as "Tuesday"
        words = f"{name}. {self.day_lines[amount].draw()}"
        self.habit_list.show_week(words, week, chosen)
        self.habit_list.stay_beside(self)

    def finish_list(self):
        give_back_focus(app_in_use())  # you may have clicked or typed in the list
        if not self.picked_up:
            self.change_mood("standing")

    def start_hopping(self):
        self.stop_hopping()
        if self.is_occupied() and not self.sitting:
            return  # signs don't hop
        self.hops_left = list(HOPS)
        self.hop_timer.start(45)

    def hop(self):
        height = self.hops_left.pop(0) if self.hops_left else 0
        self.move(self.x(), self.y() + self.height_now - height)
        self.height_now = height
        if not self.hops_left:
            self.hop_timer.stop()

    def stop_hopping(self):
        self.hops_left = []
        self.hop()

    # --- Your map ---

    def open_map(self, take_keyboard=True, view=None):
        if self.habit_list.isVisible():
            self.habit_list.close()
        story.begin()
        letters.arrive()
        goals.start_life(self.answers.get("goals") or [])
        coins.wrap_gift()
        if self.map is None:
            self.map = map_window.MapWindow()
            self.map.changed.connect(self.notice_changes)
            self.map.finished.connect(self.light_fireworks)
            self.map.ticked_habit.connect(self.tick_habit_on_map)
            self.map.ticked_late.connect(self.tick_habit_late)
            self.map.asked_for_news.connect(self.open_news)
            self.map.asked_for_old_news.connect(self.open_old_news)
        self.map.appear(take_keyboard, view)
        known = "weeks,luck,buttons,big goals,letters,calendar,shops,"
        known += "looking back,his world,his house,progress,the year,the park,the view"
        known = known.split(",")
        map_window.remember(**{f"knows about {thing}": True for thing in known})

    def open_world(self):
        self.open_map(view="world")

    def edit_habits(self):
        self.open_map(view="habits")

    def look_back(self, take_keyboard=True):
        """This month, week by week."""
        self.open_map(take_keyboard)
        self.map.look_at_month(months.this_month())

    def open_day(self, day):
        """One day, with the time of everything you did."""
        self.open_map()
        self.map.open_day(day)

    def open_plan(self):
        self.open_map(view="week")

    def show_new_map(self):
        """The map opens by itself when there's something new, so you can't miss it."""
        if not about_you.have_met() or self.meeting is not None:
            return
        is_new = story.begin()
        was_open_at = map_window.was_open_at()
        if is_new:
            self.open_map(take_keyboard=False)
            self.map.words.setText(NEW_MAP)
        elif not map_window.knows_about_weeks():
            self.open_map(take_keyboard=False, view="week")
            self.map.words.setText(NEW_WEEK)
        elif not map_window.knows_about_luck():
            self.open_map(take_keyboard=False, view="luck")
            self.map.words.setText(NEW_LUCK)
        elif not map_window.knows_about_buttons():
            self.open_map(take_keyboard=False, view=was_open_at)
            self.map.words.setText(NEW_BUTTONS)
        elif not map_window.knows_about_big_goals():
            self.open_map(take_keyboard=False, view="big")
            self.map.words.setText(NEW_BIG_GOALS)
        elif not map_window.knows_about_letters():
            self.open_map(take_keyboard=False, view="letters")
            self.map.words.setText(NEW_LETTERS)
        elif not map_window.knows_about_calendar():
            self.open_map(take_keyboard=False, view="calendar")
            self.map.words.setText(NEW_CALENDAR)
        elif not map_window.knows_about_shops():
            self.open_map(take_keyboard=False, view="shops")
            self.map.words.setText(NEW_SHOPS)
        elif not map_window.knows_about_looking_back():
            self.look_back(take_keyboard=False)
            self.map.words.setText(NEW_LOOK_BACK)
        elif not map_window.knows_about_world():
            self.open_map(take_keyboard=False, view="world")
            self.map.words.setText(NEW_WORLD)
        elif not map_window.knows_about_house():
            self.open_map(take_keyboard=False, view="home")
            self.map.words.setText(NEW_HOUSE)
        elif not map_window.knows_about_the_year():
            self.open_map(take_keyboard=False, view="life")
            self.map.words.setText(NEW_YEAR)
        elif not map_window.knows_about_the_park():
            self.open_map(take_keyboard=False, view="park")
            self.map.words.setText(NEW_PARK)
        elif not map_window.knows_about_the_view():
            self.open_map(take_keyboard=False, view="outside")
            self.map.show_new_view()
            self.map.words.setText(NEW_VIEW)
        elif not map_window.knows_about_progress():
            self.open_map(take_keyboard=False, view="progress")
            self.map.words.setText(NEW_PROGRESS)
        elif was_open_at:  # you were using it, so carry on where you were
            self.open_map(take_keyboard=False, view=was_open_at)

    def think_about_month(self):
        """A new month may have goals that were waiting for it."""
        if not self.busy() and goals.welcome():
            words = MONTH_CAME.format(month=months.name(months.this_month()))
            self.say(words, offer=(SEE_MONTH, self.open_month))

    def open_month(self):
        self.open_map(view="goals")

    def open_house(self):
        self.open_map(view="home")

    def go_to_bed(self):
        """He sleeps where he is, under a quilt, until you tap him or it's morning."""
        if self.is_occupied() or self.grab_point is not None:
            return
        if self.habit_list.isVisible():
            self.habit_list.close()
        self.gets_up = bedtime.wakes_at()
        self.change_mood("napping")
        self.say(self.lines["off to bed"].draw())

    def is_in_bed(self):
        return self.gets_up is not None

    def think_about_getting_up(self):
        if self.is_in_bed() and diary.now() >= self.gets_up:
            self.change_mood("standing")
            self.say(self.lines["morning"].draw())

    def open_about(self):
        self.open_map(view="about")

    def open_shops(self):
        self.open_map(view="shops")

    def open_book(self, name):
        """He wants to talk about one of the books on his shelf."""
        self.open_map(view="home")
        self.map.visit_thing(("bed", "from you", name))

    def open_gifts(self):
        self.open_map(view="presents")

    def open_letters(self):
        self.open_map(view="letters")

    def open_luck(self):
        self.open_map(view="luck")

    def open_his_life(self):
        life.live()
        self.open_map(view="him")

    def refresh_map(self):
        if self.map is not None and self.map.isVisible():
            self.map.appear(take_keyboard=False)

    def notice_changes(self):
        """You changed something on the map, so the list and his memory should agree."""
        self.answers["goals"] = [goal["name"] for goal in goals.life_goals()]
        self.answers["habits"] = about_you.read().get("habits") or []
        self.pick_up_book()
        self.refresh_list()

    def pick_up_book(self):
        """If you gave him one, he reads it whenever he sits down."""
        name = reading.reading_now()
        self.book_in_hand = open_book(SHOP_BOOKS[name]["picture"]) if name else None
        self.update()

    def refresh_list(self):
        if self.habit_list.isVisible():
            self.open_list()

    def is_reading(self):
        """Do you have the map or the news open?"""
        windows = [self.map, self.news_window]
        return any(window is not None and window.isVisible() for window in windows)

    # --- The news ---

    def think_about_news(self):
        """Once a day: fetch the headlines, and tell you when they're here."""
        if not about_you.have_met():
            return
        if not news.todays():
            if self.paper_round.should_go():
                self.paper_round.go()
        elif not news.was_announced() and self.can_visit():
            news.mark_as_announced()
            self.visit(self.news_lines.draw(), (READ_NEWS, self.open_news))

    def fetch_news_window(self):
        if self.habit_list.isVisible():
            self.habit_list.close()
        if self.news_window is None:
            self.news_window = NewsWindow()
            self.news_window.asked_again.connect(self.open_news)
            self.news_window.asked_for_map.connect(self.open_map)
            self.news_window.asked_for_list.connect(self.open_list)

    def open_old_news(self, day):
        """The page he kept for an earlier day. Nothing is fetched."""
        self.fetch_news_window()
        self.news_window.appear(is_fetching=False, day=day)

    def open_news(self):
        self.fetch_news_window()
        if news.todays():
            news.mark_as_announced()  # you found it before he could tell you
        else:
            self.paper_round.go()
        self.news_window.appear(self.paper_round.is_out())

    def refresh_news(self):
        if self.news_window is not None and self.news_window.isVisible():
            self.news_window.catch_up()
            if news.todays():
                news.mark_as_announced()

    # --- A task with a time ---

    def think_about_the_time(self):
        """If a task on today's list has a time, he says so. Once, and then never."""
        for step in goals.for_today():
            told = (habits.today(), step["id"], step["name"])
            is_time = clock_words.is_time_for(step["name"])
            if step.get("done") or told in self.times_said or not is_time:
                continue
            if self.is_in_bed():
                self.change_mood("standing")  # he gets up for this
            if not self.busy():
                self.times_said.add(told)
                words = self.time_lines.draw().format(task=step["name"])
                self.visit(words, (SEE_LIST, self.open_list))
            return

    # --- Coming to show you something ---

    def can_visit(self):
        """Not while you're using him, and never twice in a row."""
        waited = diary.minutes_since(self.last_visit)
        return not self.busy() and (waited is None or waited >= BETWEEN_VISITS)

    def visit(self, words, offer):
        """Step in front of your windows with something you can click."""
        self.last_visit = diary.now().isoformat()
        self.step_forward()
        self.change_mood("standing")
        self.say(words, offer=offer)
        self.bubble.timer.start(LAST_WORD)

    def think_about_visiting(self):
        """A letter and his own news, once a day. And once a week, a question."""
        if not about_you.have_met():
            return
        coins.wrap_gift()
        if coins.should_tell() and self.can_visit():
            coins.mark_as_told()
            self.visit(self.gift_lines.draw(), (OPEN_GIFT, self.open_gifts))
            return
        letters.arrive()
        if letters.should_tell() and self.can_visit():
            letters.mark_as_told()
            self.visit(self.letter_lines.draw(), (OPEN_LETTER, self.open_letters))
            return
        book = reading.something_to_tell()
        if book and self.can_visit():
            reading.mark_as_told(book)  # once is enough, even if you're busy
            offer = (HEAR_ABOUT_IT, lambda: self.open_book(book))
            self.visit(self.book_lines.draw(), offer)
            return
        life.live()
        if diary.now().hour < STORY_TIME or not self.can_visit():
            return
        day = date.fromisoformat(habits.today()).weekday()
        if life.should_tell():
            life.mark_as_told()
            self.visit(self.own_news_lines.draw(), (TELL_ME, self.open_his_life))
        elif day >= ASKS_FROM and luck.should_ask(week.monday()):
            luck.mark_as_asked(week.monday())
            self.visit(self.luck_questions.draw(), (WRITE_IT_DOWN, self.open_luck))

    # --- Adventures ---

    def think_about_adventure(self):
        """Once a minute: is it time to go, or time to come home?"""
        if not map_window.knows_about_weeks():
            return  # first things first: he needs a map
        adventure.notice()
        using = self.habit_list.isVisible() or self.bubble.isVisible()
        if using or self.trip or self.sitting or self.picked_up or self.meeting:
            return
        if self.is_reading() or self.is_in_bed():
            return
        if self.away:
            if adventure.minutes_left() == 0:
                self.come_home()
        elif adventure.is_ready_to_go():
            self.say_goodbye()

    def say_goodbye(self):
        self.step_forward()
        self.has_bag = True
        self.change_mood("standing")
        is_first = adventure.next_trip()["for"] == adventure.FIRST
        self.say(FIRST_GOODBYE if is_first else self.goodbyes.draw())
        QTimer.singleShot(WAVE, self, self.walk_off)

    def walk_off(self):
        busy = self.picked_up or self.grab_point or self.sitting
        if busy or self.habit_list.isVisible():
            self.has_bag = False  # you need him, so he'll try again in a minute
            self.update()
            return
        self.bubble.hide()
        self.stop_hopping()
        self.home_x = self.x()
        self.start_trip(self.nearest_way_out(), self.leave)

    def nearest_way_out(self):
        """Just past the left or the right edge of the screen."""
        screen = self.screen().geometry()
        if self.home_x + self.width() // 2 < screen.center().x():
            return screen.left() - self.width()
        return screen.right() + 1

    def start_trip(self, where_to, and_then):
        self.trip = (where_to, and_then)
        self.mood = "walking"
        self.facing = RIGHT if where_to > self.x() else LEFT
        self.steps_left = 0
        self.frame = WALK[0]
        self.timer.start(HURRY_HOLD)

    def take_trip_step(self):
        where_to, and_then = self.trip
        left = where_to - self.x()
        if left == 0:
            self.trip = None
            and_then()
            return
        step = min(HURRY, abs(left))
        self.move(self.x() + (step if left > 0 else -step), self.y())
        self.steps_left += 1
        self.frame = WALK[self.steps_left % len(WALK)]
        self.update()
        self.timer.start(HURRY_HOLD)

    def leave(self):
        """He's out of sight. Put a sign where he was."""
        adventure.leave()
        self.move(self.home_x, self.y())
        self.put_up_sign()
        self.visit_timer.stop()
        self.in_front = False
        send_to_desktop(self)
        self.write_diary()

    def put_up_sign(self):
        self.away = True
        self.has_bag = False
        self.change_mood("away")

    def read_sign(self):
        time = diary.in_words(max(1, math.ceil(adventure.minutes_left())))
        words = self.sign_lines.draw().replace("{time}", time)
        self.say(words.replace("{Time}", time[0].upper() + time[1:]))

    def come_home(self):
        self.away = False
        self.has_bag = True
        self.home_x = self.x()
        self.step_forward()
        self.move(self.nearest_way_out(), self.y())
        self.start_trip(self.home_x, self.arrive)

    def arrive(self):
        adventure.come_home()
        self.has_bag = False
        self.change_mood("standing")
        self.say(self.home_lines.draw())
        self.bubble.timer.start(LAST_WORD)
        self.start_hopping()
        self.write_diary()

    # --- Sitting with you ---

    def ask_about_work(self):
        self.habit_list.show_company(self.company_lines["asking"].draw())
        self.habit_list.stay_beside(self)

    def start_sitting(self, task, minutes):
        self.sitting = Sitting(task, minutes)
        self.sitting_timer.start(1000)
        self.step_forward()
        self.say_about_work("start with task" if task else "start")
        self.change_mood("working")

    def check_sitting(self):
        """Is time up? If you are away or holding it, it waits to tell you."""
        if self.sitting.is_over() and someone_is_here() and not self.picked_up:
            self.finish_sitting("finished")
            self.start_hopping()
            self.bubble.timer.start(LAST_WORD)

    def stop_sitting(self):
        self.finish_sitting("stopped")

    def finish_sitting(self, how):
        self.sitting_timer.stop()
        self.step_forward()
        self.say_about_work(how)
        minutes = self.sitting.minutes_done()
        if minutes:
            timeline.add(
                habits.today(), "sat", self.sitting.task or "", minutes=minutes
            )
        self.sitting = None
        self.change_mood("standing")

    def say_time_left(self):
        self.say_about_work("time left")

    def say_about_work(self, moment):
        words = self.company_lines[moment].draw()
        time = diary.in_words(self.sitting.minutes_left())
        length = self.sitting.length
        words = words.replace("{Time}", time.capitalize())
        words = words.replace("{Length}", length.capitalize())
        words = words.replace("{length}", length)
        self.say(words.replace("{task}", self.sitting.task))

    # --- What it does next ---

    def change_mood(self, mood):
        if self.trip:
            return  # he's walking off or back, and nothing stops him
        if self.away:
            mood = "away"  # it's a sign. It has one mood.
        if self.sitting and mood != "carried":
            mood = "working"  # it stays at its desk until you are done
        if mood in ("walking", "napping") and self.habit_list.isVisible():
            mood = "sitting"  # it stays beside the list while you use it
        self.mood = mood
        if mood != "napping":
            self.gets_up = None
        if mood == "walking":
            self.start_stroll()
        else:
            self.frame = MAIN_PICTURE[mood]
            self.timer.start(HOLD[self.frame])
        if mood in PATIENCE:
            self.fidgets_left = random.randint(*PATIENCE[mood])
        if mood in ("sitting", "napping", "working"):
            self.facing = RIGHT  # keeps the "z" the right way round
        self.update()

    def next_picture(self):
        if self.trip:
            self.take_trip_step()
        elif self.mood == "walking":
            self.take_step()
        elif self.frame != MAIN_PICTURE[self.mood]:
            self.show_picture(MAIN_PICTURE[self.mood])
        elif self.mood not in PATIENCE or self.fidgets_left > 0:
            self.fidget()
        else:
            self.change_mood(pick(NEXT_MOODS[self.mood]))

    def show_picture(self, name):
        self.frame = name
        self.update()
        self.timer.start(HOLD[name])

    def fidget(self):
        if self.mood in PATIENCE and not self.is_in_bed():
            self.fidgets_left -= 1
        self.show_picture(pick(FIDGETS[self.mood]))

    # --- Walking ---

    def start_stroll(self):
        if self.home_x is None:
            self.home_x = self.x()
        self.facing = random.choice([LEFT, RIGHT])
        self.steps_left = random.randint(4, 10) * len(WALK)
        self.timer.start(WALK_HOLD)

    def take_step(self):
        if self.steps_left == 0:
            self.change_mood(pick(NEXT_MOODS["walking"]))
            return

        screen = self.screen().availableGeometry()
        furthest_left = max(self.home_x - PATCH, screen.left())
        furthest_right = min(self.home_x + PATCH, screen.right() - self.width())

        # Turn around at the edge of its patch or the screen
        next_x = self.x() + STRIDE * self.facing
        if next_x < furthest_left:
            self.facing = RIGHT
        elif next_x > furthest_right:
            self.facing = LEFT

        self.move(self.x() + STRIDE * self.facing, self.y())
        self.steps_left -= 1
        self.frame = WALK[self.steps_left % len(WALK)]
        self.update()
        self.timer.start(WALK_HOLD)

    # --- Talking ---

    def say(self, text, look_up=None, offer=None):
        if self.habit_list.isVisible():
            self.habit_list.close()  # one piece of paper at a time
        self.last_words = (text, look_up, offer)
        self.bubble.say(self, text, look_up, offer)

    def busy(self):
        return (
            self.mood in ("napping", "carried")
            or self.bubble.isVisible()
            or self.meeting is not None
            or self.is_reading()
            or self.habit_list.isVisible()
            or self.is_occupied()
        )

    def make_remark(self):
        if self.busy():
            self.remark_timer.start(MINUTE)  # try again in a minute
            return
        self.remarks_made += 1
        line = self.question_about_week()
        if line is None and self.remarks_made % PERSONAL_EVERY == 0:
            line = self.personal_line()
        elif line is None and self.remarks_made % LIFE_EVERY == 0:
            line = self.last_small_talk = life.small_talk(self.last_small_talk)
        if line is None:
            moment = self.mood if self.mood in self.lines else "thinking"
            line = self.lines[moment].draw()
        self.say(line)
        self.remark_timer.start(random.randint(*REMARK_GAP) * MINUTE)

    def question_about_week(self):
        """He asks once a week, and only if you haven't planned it."""
        if self.asked_week == week.monday() or week.plan() or not goals.on_the_map():
            return None
        self.asked_week = week.monday()
        self.write_diary()
        return self.week_questions.draw()

    def personal_line(self):
        """A line about you, using only what you chose to tell it."""
        known = {
            "you": self.answers.get("your name"),
            "me": self.answers.get("my name"),
            "less": pick_one(self.answers.get("less of")),
        }
        for _ in ABOUT_YOU:
            line = self.personal_lines.draw()
            if all(known[gap] for gap in known if "{" + gap + "}" in line):
                return line.format(**known)
        return None

    def share_fact(self):
        if self.busy():
            self.fact_timer.start(MINUTE)
            return
        self.tell_me_something()

    def tell_me_something(self):
        self.times_told += 1
        deck = self.books if self.times_told % BOOK_EVERY == 0 else self.facts
        card = deck.draw()
        self.say(card["text"], card["look up"])
        self.plan_fact(FACT_GAP)
        self.write_diary()

    def plan_fact(self, minutes):
        self.next_fact = (diary.now() + timedelta(minutes=minutes)).isoformat()
        self.fact_timer.start(int(minutes * MINUTE))

    def say_that_again(self):
        self.say(*self.last_words)

    # --- How it looks ---

    def paintEvent(self, event):
        painter = QPainter(self)
        if self.away:
            draw_thing(painter, things_art.SIGN, SCALE)
            return
        if self.is_in_bed():
            bedtime.draw_in_bed(painter, self.frame, SCALE, wearing=WEARING)
            return
        draw_elephant(painter, self.frame, SCALE, mirrored=self.facing == LEFT)
        if self.book_in_hand and self.frame.startswith("sit"):
            painter.save()
            painter.translate(*(spot * SCALE for spot in BOOK_SPOT))
            draw_thing(painter, self.book_in_hand, SCALE)
            painter.restore()
        if self.has_bag:
            across, down = things_art.BAG_SPOT
            if self.facing == LEFT:
                across = GRID - across - len(things_art.BAG[0])
            painter.translate(across * SCALE, down * SCALE)
            draw_thing(painter, things_art.BAG, SCALE, mirrored=self.facing == LEFT)
            painter.resetTransform()
        if self.coins_earned:
            self.draw_coins(painter)

    def draw_coins(self, painter):
        """A little label, such as "+5"."""
        words = f"+{self.coins_earned}"
        painter.setFont(COIN_FONT)
        wide = 24 + painter.fontMetrics().horizontalAdvance(words)
        if self.facing == LEFT:  # over his back, and never over his face
            painter.translate(self.width() - wide, 0)
        draw_paper(painter, 0, wide, 20)
        painter.setPen(INK)
        painter.drawText(18, 14, words)
        painter.translate(6, 6)
        draw_thing(painter, COIN, 1)

    # --- When you touch it ---

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not self.trip:
            self.stop_hopping()
            self.grab_point = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if self.grab_point is None:
            return
        if not self.picked_up:
            moved = event.position().toPoint() - self.grab_point
            if moved.manhattanLength() < QApplication.startDragDistance():
                return  # only a wobble, so this may still be a tap
            self.pick_up()
        self.move(event.globalPosition().toPoint() - self.grab_point)

    def pick_up(self):
        self.picked_up = True
        self.tap_timer.stop()
        moment = "woken up" if self.mood == "napping" else "picked up"
        self.change_mood("carried")
        if not self.habit_list.isVisible() and not self.is_occupied():
            self.say(self.lines[moment].draw())

    def mouseReleaseEvent(self, event):
        if event.button() != Qt.MouseButton.LeftButton or self.grab_point is None:
            return
        self.grab_point = None
        if self.picked_up:
            self.put_down()
        else:
            self.tap_timer.start(QApplication.doubleClickInterval())

    def put_down(self):
        self.picked_up = False
        self.home_x = self.x()  # wherever you put it is its new patch
        self.write_diary()
        if self.habit_list.isVisible() or self.sitting:
            self.change_mood("sitting")
            return
        self.change_mood("standing")
        if self.away:
            return
        if not self.bubble.isVisible():  # let it finish its last sentence
            self.say(self.lines["put down"].draw())

    def answer_tap(self):
        if self.habit_list.isVisible() or self.trip:
            return
        if self.away:
            self.read_sign()
            return
        if self.sitting:
            self.say_time_left()
            return
        moment = "woken up" if self.mood == "napping" else "tapped"
        self.change_mood("standing")
        self.say(self.lines[moment].draw())

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.tap_timer.stop()
            if self.habit_list.isVisible():
                self.habit_list.close()
            else:
                self.open_list()

    def moveEvent(self, event):
        if self.bubble.isVisible():
            self.bubble.stay_near(self)
        if self.picked_up:
            self.habit_list.stay_beside(self)

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        menu.addAction("Your map", self.open_map)
        menu.addAction("Today's list", self.open_list)
        menu.addAction("Letters", self.open_letters)
        menu.addAction("The shops", self.open_shops)
        menu.addAction("His home", self.open_house)
        menu.addAction("Send him to bed", self.go_to_bed)
        menu.addAction("Your luck", self.open_luck)
        menu.addAction("What he's been up to", self.open_his_life)
        menu.addAction("Today's news", self.open_news)
        menu.addAction("Tell me something", self.tell_me_something)
        if self.last_words:
            menu.addAction("Say that again", self.say_that_again)
        menu.addAction("What is all this?", self.open_about)
        menu.addSeparator()
        words = "Change my answers" if about_you.have_met() else "Introduce yourself"
        menu.addAction(words, self.meet)
        at_login = menu.addAction("Open when I log in")
        at_login.setCheckable(True)
        at_login.setChecked(login.is_on())
        at_login.toggled.connect(login.switch)
        menu.addAction("Close", QApplication.quit)
        menu.exec(event.globalPos())


def pick_one(items):
    return random.choice(items) if items else None


def on_a_screen(spot):
    """Is this spot still visible? A second monitor may have gone."""
    if len(spot) != 2 or not all(isinstance(number, int) for number in spot):
        return False
    middle = QPoint(*spot) + QPoint(GRID * SCALE // 2, GRID * SCALE // 2)
    return QApplication.screenAt(middle) is not None


def main():
    asked_for = "find" in sys.argv  # the Dock icon starts it with this word

    # Only one elephant at a time
    diary.FOLDER.mkdir(exist_ok=True)
    lock = QLockFile(str(diary.FOLDER / "elephant.lock"))
    lock.setStaleLockTime(0)
    if not lock.tryLock(100):
        if asked_for:
            doorbell.ring()
        else:
            print("The elephant is already on your desktop.")
        return

    your_app = app_in_use()
    app = QApplication([])
    hide_dock_icon()
    QTimer.singleShot(600, lambda: give_back_focus(your_app))

    elephant = Elephant()
    app.aboutToQuit.connect(elephant.write_diary)
    spot = elephant.pos()
    elephant.show()
    send_to_desktop(elephant)
    if elephant.home_x is not None:
        elephant.move(spot)  # appearing nudges it up a little, so put it back

    elephant.bell = doorbell.listen(elephant.come_here)
    if asked_for:
        QTimer.singleShot(500, elephant.come_here)
    else:
        QTimer.singleShot(3000, elephant.greet)
    if not about_you.have_met():
        QTimer.singleShot(4000, elephant.meet)
    QTimer.singleShot(5000, elephant.show_new_map)
    app.exec()


if __name__ == "__main__":
    main()
