"""The Day page: your tasks on the left, and your habits on the right.

A task is for one day. A habit is for every day. It opens on today, and you can walk
to any other day, with him. When you add something, he asks which goal it's for.
"""

from datetime import date

import about_you
import goals
import habits
import look_back
import news
import week
import world
from calendar_pages import tick_icon
from map_rows import LEFT, Entry, Progress, Step

TALL = 176  # how much room each list has
CHOICES = 14  # how many days you can choose from, for a task


def day_name(day):
    """Such as "today", "tomorrow", or "Thursday 31 December"."""
    near = {
        habits.yesterday(): "yesterday",
        habits.today(): "today",
        look_back.add_days(habits.today(), 1): "tomorrow",
    }
    when = date.fromisoformat(day)
    return near.get(day) or f"{when:%A} {when.day} {when:%B}"


def how_many(homes):
    """The small words beside a task or a habit."""
    count = len(homes)
    return ("what for?", "1 goal >")[count] if count < 2 else f"{count} goals >"


class TaskRow(Step):
    """Something for one day. Tick it, or click on the right to say what it's for."""

    def __init__(self, step):
        super().__init__(step, LEFT - 12)
        self.show_homes(week.bigger_than(step))

    def show_homes(self, homes):
        names = [goal["name"] for goal in homes]
        self.side = how_many(names)
        self.setToolTip("\n".join([self.step["name"], *(f"for: {n}" for n in names)]))

    def side_words(self):
        return self.side


class HabitRow(TaskRow):
    """A habit, which has its words instead of a name tag."""

    can_remove = False  # you put habits away on their own page

    def __init__(self, habit, is_done):
        Step.__init__(self, {"id": habit, "name": habit, "done": is_done}, LEFT - 12)
        self.show_homes(week.habit_homes(habit))

    def mousePressEvent(self, event):
        if event.position().x() >= self.buttons_start():
            self.planned.emit(self.step["id"])
        else:
            self.ticked.emit(self.step["id"])


class PlannerPages:
    """MapWindow is built on top of this, so "self" is the window."""

    def open_today(self):
        self.go_to_day(habits.today())

    def go_to_day(self, day):
        """Any day, behind you or ahead."""
        self.day_open = day
        self.look_at("day")

    def next_door(self, by):
        self.go_to_day(look_back.add_days(self.day_open, by))

    def show_days(self):
        """The road with seven days on it, above the lists."""
        days = look_back.week_from(look_back.monday_of(self.day_open))
        for day in days:
            tasks = self.tasks_on(day["day"])
            day["tasks"] = [bool(task.get("done")) for task in tasks]
        self.days.show_days(days, self.day_open)

    def tasks_on(self, day):
        """Behind you, it's what you finished. Whatever you didn't, came along."""
        if day >= habits.today():
            return goals.tasks_on(day)
        finished = look_back.finished_by_tag(day, day)
        return [
            {"id": tag, "name": name, "done": day}
            for tag, (_, name, is_goal) in finished.items()
            if not is_goal
        ]

    def show_day(self):
        self.show_tasks()
        left, self.rows = self.rows, self.other_rows  # the same tools, on the right
        self.show_daily_habits()
        self.rows = left

    def add_top(self, words, things, done, about):
        about = "" if things else about
        bar = Progress(words, done, len(things), about, can_click=False)
        self.rows.addWidget(bar)

    # --- Tasks ---

    def show_tasks(self):
        day, today = self.day_open, habits.today()
        tasks = self.tasks_on(day)
        done = sum(1 for task in tasks if task.get("done"))
        fine = "none, and that's fine"
        self.add_top(f"TASKS for {day_name(day)}", tasks, done, fine)
        if day >= today:
            self.add_field(f"Add a task for {day_name(day)}", self.add_task, box=day)
        else:
            self.add_words("What you didn't finish came along to today.")
        rows = [self.task_row(task) for task in tasks]
        if not tasks and day == today:
            rows.append(self.free_day_row())
        self.add_scroll(rows, TALL)
        buttons = [
            ("< day before", lambda: self.next_door(-1)),
            ("day after >", lambda: self.next_door(1)),
        ]
        if day != today:
            buttons.append(("Today", self.open_today))
        elif self.has_page_waiting():
            buttons.append(("Read my page", lambda: self.look_at("progress")))
        self.add_buttons(*buttons)

    def task_row(self, task):
        if self.day_open < habits.today():
            row = Entry(task["name"], "", False, tick_icon(True))
            row.stay_still()
            return row
        row = TaskRow(task)
        row.ticked.connect(self.tick_step)
        row.planned.connect(lambda tag: self.ask_which_goal(tag, then="day"))
        row.removed.connect(self.take_off_day)
        return row

    def take_off_day(self, tag):
        """Not that day after all. It isn't gone: it's in your odds and ends."""
        goals.set_day(tag, None)
        self.say("not today")
        self.refresh()
        self.tell_the_others()

    def free_day_row(self):
        """Some days have no tasks. You can say so, and then the day is done."""
        is_free = world.is_free()
        row = Entry("No tasks today", "", is_free, tick_icon(is_free))
        row.picked.connect(self.tick_free_day)
        return row

    def tick_free_day(self):
        self.say("free day" if world.tick_free() else "undone")
        self.refresh()
        self.tell_the_others()

    def add_task(self, name):
        """Something for this day. Then he asks which of the week's goals it's for."""
        tag = goals.add_loose(name)
        goals.set_day(tag, max(self.day_open, habits.today()))
        self.tell_the_others()
        if week.choices():
            self.ask_which_goal(tag, then="day")
        else:
            self.refresh()
        self.say("new task")
        return tag

    # --- Habits ---

    def show_daily_habits(self):
        day, today = self.day_open, habits.today()
        mine = about_you.read().get("habits") or []
        names = mine if day >= today else look_back.habits_on(day)
        if day < min(look_back.diary_of_ticks(), default=today):
            names = []  # before you began
        ticked = habits.done_on(day)
        done = sum(1 for habit in names if habit in ticked)
        self.add_top("HABITS for every day", names, done, "none yet")
        if day > today:
            self.add_words("They come round every day. Tick them when it's here.")
        elif day == habits.yesterday():
            self.add_words("Did one and forgot to say? Tick it now. It still counts.")
        elif day < today:
            self.add_words("This is how it went. No marks, no red pen.")
        elif len(mine) < habits.MOST:
            example = "Add a habit, such as: read ten pages"
            self.add_field(example, self.add_habit, box="habit")
        else:
            self.add_words("Eight habits. That's as many as fit in a day.")
        self.add_scroll([self.daily_row(name, name in ticked) for name in names], TALL)
        buttons = [("Change or put away", lambda: self.look_at("habits"))]
        if day <= today:
            buttons.append(("The whole day >", lambda: self.open_day(day)))
        if day < today and day in news.days():
            buttons.append(("Its news >", lambda: self.asked_for_old_news.emit(day)))
        self.add_buttons(*buttons)

    def daily_row(self, name, is_done):
        """You can tick today's, and yesterday's if you forgot."""
        day = self.day_open
        if day == habits.today():
            row = HabitRow(name, is_done)
            row.ticked.connect(self.tick_for_today)
            row.planned.connect(lambda name: self.ask_habit_goal(name, then="day"))
            return row
        row = Entry(name, "", False, tick_icon(is_done))
        if day == habits.yesterday():
            row.picked.connect(lambda: self.tick_late(name))
        else:
            row.stay_still()
        return row

    # --- Which goals is a habit for? ---

    def ask_habit_goal(self, name, then):
        self.linking_habit, self.after_linking = name, then
        self.look_at("link habit")

    def show_link_habit(self):
        name = self.linking_habit
        self.add_title(name)
        self.add_words("A habit. Which goals for this week does it help? Or none.")
        homes = week.habit_homes(name)
        linked = [goal["id"] for goal in homes]
        choices = week.choices(homes)
        self.add_week_links(choices, linked, goals.set_habit_homes, name)

    # --- Which day is a task for? ---

    def buttons_for_task(self, tag):
        """On the page that asks what it's for: its day, and the week's plan."""
        day = goals.day_of(goals.find(tag))
        words = f"For {day_name(day)}" if day else "Which day?"
        buttons = [(words, lambda: self.ask_which_day(tag, then="link step"))]
        plan = [step["id"] for step in week.plan()]
        if plan and tag not in plan:
            buttons.append(("+ my week", lambda: self.pick_for_week(tag)))
        return buttons

    def ask_which_day(self, tag, then=None):
        """Choose a day for a task. Then you're back where you were."""
        self.dating, self.after_dating = tag, then or self.view
        self.look_at("link day")
        self.words.setText("")

    def show_link_day(self):
        step = goals.find(self.dating)
        self.add_title(step["name"])
        self.add_words("Which day is it for? It joins your tasks when that day comes.")
        chosen = goals.day_of(step)
        rows = []
        for ahead in range(CHOICES):
            day = look_back.add_days(habits.today(), ahead)
            count = len(goals.tasks_on(day))
            side = f"{count} task{'s' * (count > 1)}" if count else ""
            words = day_name(day)
            row = Entry(words[0].upper() + words[1:], side, day == chosen)
            row.picked.connect(lambda day=day: self.pick_day(day))
            rows.append(row)
        row = Entry("No special day", "", chosen is None)
        row.picked.connect(lambda: self.pick_day(None))
        rows.insert(0, row)
        self.add_scroll(rows, 236)

    def pick_day(self, day):
        goals.set_day(self.dating, day)
        self.look_at(self.after_dating)
        self.say("planned" if day else "not today")
        self.tell_the_others()
