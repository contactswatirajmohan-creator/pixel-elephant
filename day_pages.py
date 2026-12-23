"""The page for one single day: what you did, and the order you did it in."""

from datetime import date

from PySide6.QtGui import QFontMetrics

import about_you
import diary
import habits
import look_back
import luck
import timeline
import world
import your_books
from calendar_pages import tick_icon
from look_pages import WeekSky
from map_page import STORY_FONT, cut_into_pages
from map_rows import Entry, star_icon
from month_sets import fact_for, in_words
from world_places import PLACES


def by_the_clock(thing):
    """For putting a day in order. It ends at 3 AM, so 1 AM comes after 11 PM."""
    at = thing[0]
    if at is None:
        return 2, ""  # we don't know when, so it goes at the end
    return int(at < f"{habits.DAY_ENDS:02}:00"), at


def how_long(minutes):
    """Such as "25 min", or "1 h 10 min"."""
    hours, rest = divmod(minutes, 60)
    if not hours:
        return f"{rest} min"
    return f"{hours} h {rest} min" if rest else f"{hours} h"


class DayPages:
    """MapWindow is built on top of this, so "self" is the window."""

    def open_day(self, day):
        """Open a day, and keep the week and the month behind it in step."""
        self.day_open = min(day, habits.today())
        self.keep_in_step(look_back.monday_of(self.day_open))
        self.look_at("one day")

    def show_one_day(self):
        day = self.day_open
        monday = look_back.monday_of(day)
        is_this_week = monday == look_back.monday_of(habits.today())
        back = "< This week" if is_this_week else "< That week"
        self.add_buttons(
            (back, lambda: self.open_week(monday)),
            ("Edit my habits", lambda: self.look_at("habits")),
            ("Legend", self.show_legend),
        )
        skies = WeekSky(look_back.week_from(monday), day)
        skies.picked.connect(self.open_day)
        self.rows.addWidget(skies)
        self.add_scroll(self.rows_of_day(day), 172)
        before, after = look_back.add_days(day, -1), look_back.add_days(day, 1)
        buttons = [("< day before", lambda: self.open_day(before))]
        if day < habits.today():
            buttons.append(("day after >", lambda: self.open_day(after)))
        self.add_buttons(*buttons)

    def rows_of_day(self, day):
        """What you did and what you didn't, with the time of each tick."""
        found = look_back.days_between(day, day)[0]
        times = timeline.times(day)
        mine = about_you.read().get("habits") or []
        rows = []
        names = look_back.habits_on(day) if found["part"] is not None else []
        if names:
            count = sum(1 for name in names if name in found["done"])
            rows.append(self.heading(f"Habits: {count} of {len(names)}"))
        for name in names:
            is_done = name in found["done"]
            side = times.get(("habit", name), "")
            row = Entry(name, side, is_chosen=False, draw_icon=tick_icon(is_done))
            if day == habits.today() and name in mine:
                row.picked.connect(lambda name=name: self.tick_for_today(name))
            elif day == habits.yesterday():
                row.picked.connect(lambda name=name: self.tick_late(name))
            else:
                row.stay_still()
            rows.append(row)
        for title, things in (
            ("Finished for your goals", self.steps_of_day(day, times)),
            ("And", self.extras_of_day(day, times)),
        ):
            if things:
                rows.append(self.heading(title))
            for at, words, icon, action in things:
                row = Entry(words, at or "", is_chosen=False, draw_icon=icon)
                if action:
                    row.picked.connect(action)
                else:
                    row.stay_still()
                rows.append(row)
        return rows

    def tick_late(self, habit):
        """You did it yesterday, and only remembered now."""
        if self.day_open == habits.yesterday():  # it may have turned 3 AM
            self.ticked_late.emit(habit)
        else:
            self.appear(take_keyboard=False)

    def steps_of_day(self, day, times):
        return [
            (times.get(("step", tag)), name, tick_icon(True), None)
            for tag, (_, name, _) in look_back.finished_by_tag(day, day).items()
        ]

    def extras_of_day(self, day, times):
        """The brave thing, the time you sat with him, and his postcard."""
        found = [
            (times.get(("brave", door["dare"])), door["dare"], star_icon, None)
            for door in luck.doors()
            if door["day"] == day
        ]
        for at, minutes, task in timeline.sittings(day):
            words = f"Sat with me, {how_long(minutes)}" + (f": {task}" if task else "")
            found.append((at, words, star_icon, None))
        for book in your_books.finished_on(day):
            open_it = lambda tag=book["id"]: self.open_your_book(tag)  # noqa: E731
            found.append(("notes >", f"Read {book['title']}", star_icon, open_it))
        for card in world.cards():
            if card["day"] == day:
                words = f"Postcard: {PLACES[card['place']]['short']}"
                found.append(("read >", words, None, lambda: self.see_card(day)))
        return found

    def see_card(self, day):
        self.world_card = day
        self.look_at("world")

    def day_pages(self):
        """How far the day grew, and then the whole day in order."""
        day = self.day_open
        found = look_back.days_between(day, day)[0]
        part = found["part"]
        times = timeline.times(day)
        sittings = timeline.sittings(day)
        things = [(times.get(("habit", name)), name) for name in found["done"]]
        things += [thing[:2] for thing in self.steps_of_day(day, times)]
        things += [
            (times.get(("brave", door["dare"])), f"{door['dare']} (brave!)")
            for door in luck.doors()
            if door["day"] == day
        ]
        things += [
            (None, f"finished a book: {book['title']}")
            for book in your_books.finished_on(day)
        ]
        things += [
            (at, f"sat with me for {how_long(minutes)}" + (f": {task}" if task else ""))
            for at, minutes, task in sittings
        ]
        things.sort(key=by_the_clock)
        if part is not None:
            text = in_words(part, day)
        elif things:
            text = "This was before we started on habits."
        else:
            text = "We didn't know each other yet. I was around, though."
        total = sum(minutes for _, minutes, _ in sittings)
        if total:
            text += f" We sat together for {how_long(total)}."
        if part is not None:
            text += "\n\n" + fact_for(part, day)
        known = [(at, words) for at, words in things if at]
        others = [words for at, words in things if not at]
        if known:
            text += "\n\nThe day, in order:"
            text += "".join(f"\n{at} {words}" for at, words in known)
        if others:
            text += "\n\n" + ("Some time that day:" if known else "What you did:")
            text += "".join(f"\n{words}" for words in others)
        if part is not None and not things:
            is_today = day == habits.today()
            text += "\n\n" + (
                "Nothing yet. The day's still warm."
                if is_today
                else "Nothing written down. Some days are like that. It's allowed."
            )
        if day == habits.yesterday() and part is not None and part < 1:
            text += (
                "\n\nDid you do one and forget to say? Tick it now. It still counts."
            )
        title = f"{date.fromisoformat(day):%A}, {diary.in_full(day)}"
        page = {**self.words_page(title, text), "sky": (part or 0, day)}
        box = self.page.words_box(page)
        letters = QFontMetrics(STORY_FONT, self.page)
        return [{**page, "text": cut} for cut in cut_into_pages(text, letters, box)]
