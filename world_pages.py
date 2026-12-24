"""The page for his world: your lanterns, the places, and his postcards."""

from datetime import date

import about
import about_you
import diary
import goals
import habits
import world
from calendar_pages import tick_icon
from map_rows import Entry
from world_places import PLACES


class WorldPages:
    """MapWindow is built on top of this, so "self" is the window."""

    def show_world(self):
        count = world.how_many_open()
        left = world.to_next()
        if left is None:
            self.add_words("Every place is open. You lit all of it.")
        else:
            self.add_total(words_to_next(*left), *left)
        tasks, mine = goals.for_today(), about_you.read().get("habits") or []
        done = sum(1 for task in tasks if task.get("done"))
        ticked = sum(1 for one in mine if one in habits.done_on(habits.today()))
        need = world.habits_needed(len(mine))
        to_tick = f"Tick {need} habits: {ticked} so far" if mine else "Add a few habits"
        self.rows.addWidget(self.heading("How to earn them today"))
        for what, words, worth in (
            ("tasks", f"Finish your tasks: {done} of {len(tasks)}", world.FOR_TASKS),
            ("habits", to_tick, world.FOR_HABITS),
        ):
            is_lit = world.is_lit(what)
            row = Entry(words, f"+{worth}", is_lit, tick_icon(is_lit))
            row.picked.connect(lambda: self.open_today())
            if what == "tasks" and not is_lit and not goals.for_today():
                row = self.free_day_row()
            self.rows.addWidget(row)
        rows = []
        cards = world.cards()
        if cards:
            rows.append(self.heading("Postcards"))
        for card in cards:
            day = date.fromisoformat(card["day"])
            words = f"{day.day} {day:%b}: {PLACES[card['place']]['short']}"
            is_chosen = self.world_card == card["day"]
            row = Entry(words, "read >" if card.get("seen") else "new >", is_chosen)
            row.picked.connect(lambda day=card["day"]: self.read_card(day))
            rows.append(row)
        rows.append(self.heading(f"Places ({count} of {len(PLACES)} open)"))
        for number, place in enumerate(PLACES):
            is_open = number < count
            words = place["name"] if is_open else "Still dark"
            side = "visit >" if is_open else f"at {world.NEEDS[number]}"
            is_chosen = self.world_card is None and number == self.world_place
            row = Entry(words, side, is_chosen)
            row.picked.connect(lambda number=number: self.read_place(number))
            rows.append(row)
        self.add_scroll(rows, 142)
        self.add_buttons(("What are lanterns for?", self.explain_lanterns))

    def explain_lanterns(self):
        self.section = [title for title, _ in about.SECTIONS].index(about.LANTERNS)
        self.look_at("about")

    def open_world(self):
        """Start with whatever is new: a place, or else a postcard."""
        if world.has_new_place():
            newest = world.how_many_open() - 1
            world.mark_places_as_seen()
            self.read_place(newest, slowly=True)
            self.world.celebrate()
            self.changed.emit()
        elif world.has_new_card():
            card = next(c for c in world.cards() if not c.get("seen"))
            self.read_card(card["day"])
        elif self.world_card:
            self.read_card(self.world_card)
        else:
            self.read_place(self.world_place)

    def read_place(self, number, slowly=False):
        self.world_card = None
        self.world_place = max(0, min(number, len(PLACES) - 1))
        place = PLACES[self.world_place]
        have = world.lanterns()
        if self.world_place < world.how_many_open():
            page = {"kind": "world", "title": place["name"], "text": place["story"]}
        else:
            more = world.NEEDS[self.world_place] - have
            words = "1 more lantern" if more == 1 else f"{more} more lanterns"
            text = f"{place['hint']}\n\nIt opens with {words}. I don't go into the "
            text += "dark without them. I'm brave. I'm not an idiot."
            page = {"kind": "world", "title": "Somewhere dark", "text": text}
        self.show_page(page, slowly)

    def read_card(self, day):
        found = [card for card in world.cards() if card["day"] == day]
        if not found:
            self.read_place(self.world_place)
            return
        card = found[0]
        is_new = not card.get("seen")
        if is_new:
            world.mark_card_as_seen(day)
        self.world_card = day
        self.world_place = card["place"]
        place = PLACES[card["place"]]
        when = f"{diary.in_full(day)}. {world.what_you_did(card)}".strip()
        text = f"{place['cards'][card['number']]}\n\n{when}"
        page = {"kind": "card", "title": place["name"], "text": text}
        self.show_page(page, slowly=is_new)
        if is_new:
            self.changed.emit()

    def leaf_world(self, by):
        """From place to place, or from postcard to postcard."""
        if self.world_card is None:
            self.read_place(self.world_place + by)
            return
        days = [card["day"] for card in reversed(world.cards())]
        self.read_card(days[days.index(self.world_card) + by])

    def place_in_world(self):
        """For the buttons under the page: which one this is, and how many."""
        if self.world_card is None:
            return self.world_place + 1, len(PLACES)
        days = [card["day"] for card in reversed(world.cards())]
        return days.index(self.world_card) + 1, len(days)

    def show_where_he_is(self):
        """He walks to the place you're reading about, unless it's dark there."""
        count = world.how_many_open()
        at = min(self.world_place, count - 1)
        if self.world.isHidden():
            self.world.put_him_at(at)
        self.world.show_world(count, self.world_place)
        if self.world.going_to != self.world.spot_of(at):
            self.world.walk_to(at)


def words_to_next(have, needed):
    more = needed - have
    if more == 1:
        return "1 more lantern opens a new place"
    return f"{more} more lanterns open a new place"
