"""The pages for his house: everything in it, and what he says about each thing."""

from datetime import date

import adventure
import coins
import diary
import goals
import house
import your_books
from house_map import BED, NOTE
from map_rows import Entry
from shop_pages import KEPT
from shop_things import THINGS, looks_of, part_of

LIST = 196  # how tall the list is
ROW = 29  # and each line in it
HEADING = 24


def is_bare(corner, here):
    """There's nothing in this corner yet, apart from what was his already."""
    return corner in house.EMPTY and all(kind == "his" for _, kind, _ in here)


class HousePages:
    """MapWindow is built on top of this, so "self" is the window."""

    def show_home(self):
        things = house.everything()
        if self.at_home not in things:
            self.at_home = things[0]
        rows = []
        for corner, (title, _, _) in house.CORNERS.items():
            rows.append(self.heading(title))
            here = [thing for thing in things if thing[0] == corner]
            for thing in here:
                name, side = self.words_for(thing)
                row = Entry(name, side, thing == self.at_home)
                row.picked.connect(lambda thing=thing: self.go_to_thing(thing))
                rows.append(row)
            if corner == "bed":
                count = len(goals.life_goals())
                side = f"{count} >" if count else "add >"
                row = Entry("What you want from life", side, False)
                row.picked.connect(lambda: self.look_at("life"))
                rows.append(row)
            if corner == "books":
                count = len(your_books.on_the_shelf())
                row = Entry("Your books", f"{count} >" if count else "add >", False)
                row.picked.connect(lambda: self.look_at("books"))
                rows.append(row)
            if is_bare(corner, here):
                row = Entry(house.EMPTY[corner], "", False)
                row.stay_still()
                rows.append(row)
        self.add_scroll(rows, LIST)
        self.add_home_buttons()

    def words_for(self, thing):
        """Its name in the list, and the word beside it."""
        _, kind, name = thing
        if kind == "his":
            return house.HIS_OWN[name]["name"], ""
        if kind == "souvenir":
            return house.souvenirs()[name]["name"], "trip"
        side = "his"
        if coins.is_wearing(name):
            side = "wearing"
        elif house.is_book(name):
            side = self.book_side(name)
        return THINGS[name]["name"], side

    def add_home_buttons(self):
        """What you can do with the thing you're looking at."""
        _, kind, name = self.at_home
        if self.at_home == BED and self.house.is_bedtime:
            self.add_buttons(("Wake him up", self.wake_him), yellow=True)
        elif self.at_home == BED:
            self.add_buttons(("Send him to bed", self.send_to_bed), yellow=True)
        elif kind == "from you" and part_of(name):
            words = "Take it off" if coins.is_wearing(name) else "Put it on him"
            self.add_buttons((words, lambda: self.change_clothes(name)), yellow=True)
        elif kind == "from you" and house.is_book(name):
            self.add_book_buttons(name)
        self.add_buttons(("Go outside", self.go_outside), ("The park >", self.to_park))

    def open_home(self):
        """Start with whatever he brought back from his last trip, if it's new."""
        if adventure.has_something_new():
            adventure.mark_as_seen()
            newest = len(house.souvenirs()) - 1
            self.visit_thing(("souvenirs", "souvenir", newest), slowly=True)
        else:
            self.visit_thing(self.at_home)

    def go_to_thing(self, thing):
        """You clicked it. If it's his bed, he gets in."""
        if thing == NOTE:
            self.look_at("life")
            return
        if self.view != "home" and thing[1] != "yours":
            self.look_at("home")  # you were on the page about your books
        if thing == BED and not self.house.is_bedtime:
            self.send_to_bed()
        else:
            self.visit_thing(thing)

    def open_souvenir(self, number):
        """You clicked something from a trip, on the road of the Progress page."""
        self.look_at("home")
        self.visit_thing(("souvenirs", "souvenir", number), slowly=True)

    def send_to_bed(self):
        self.house.is_bedtime = True
        self.visit_thing(BED)
        self.say("into bed")

    def wake_him(self):
        self.house.is_bedtime = False
        self.visit_thing(BED)
        self.say("out of bed")

    def visit_thing(self, thing, slowly=False):
        """Read about one thing. If it's gone, start at the bed again."""
        if thing[1] == "yours":
            self.open_your_book(thing[2])
            return
        things = house.everything()
        self.at_home = thing if thing in things else things[0]
        self.scroll_to(self.at_home)
        self.show_page(self.page_about(self.at_home), slowly)

    def scroll_to(self, thing):
        """Move the list, if this line is above or below what you can see."""
        top, things = 0, house.everything()
        for corner in house.CORNERS:
            here = [one for one in things if one[0] == corner]
            top += HEADING
            if thing in here:
                top += here.index(thing) * ROW
                break
            top += len(here) * ROW
            if corner in ("bed", "books") or is_bare(corner, here):
                top += ROW  # a line that isn't a thing
        self.scrolled = max(top + ROW - LIST, min(self.scrolled, top - HEADING), 0)

    def page_about(self, thing):
        _, kind, name = thing
        if kind == "his":
            about = house.HIS_OWN[name]
            return {"kind": "home", "title": about["name"], "text": about["words"]}
        if kind == "souvenir":
            return self.souvenir_page(name)
        if house.is_book(name):
            return self.book_page(name)
        what, note = THINGS[name], house.note_on(name)
        why = f"You wrote: \"{note['note']}\"" if note.get("note") else KEPT
        when = f"You gave me this. {diary.in_full(note['day'])}."
        text = f"{what['words']}\n\n{when}\n\n{why}"
        return {"kind": "home", "title": what["name"], "text": text, **looks_of(what)}

    def souvenir_page(self, number):
        """Where he found it, and what you did that week to earn it."""
        thing, trip = adventure.shelf()[number]
        day = date.fromisoformat(trip["home"][:10])
        where = f"{thing['place']}, {day.day} {day:%B %Y}."
        text = "\n\n".join([where, thing["story"], trip["why"], thing["note"]])
        return {"kind": "souvenir", "title": thing["name"], "text": text}

    def leaf_home(self, by):
        things = house.everything()
        self.visit_thing(things[things.index(self.at_home) + by])

    def place_in_house(self):
        things = house.everything()
        return things.index(self.at_home) + 1, len(things)
