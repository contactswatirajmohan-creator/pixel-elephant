"""The shops, and everything you and he have given each other."""

from PySide6.QtCore import QTimer

import about
import coins
import diary
import goals
import habits
import shop_art
from book_pages import BookPages
from house_map import NOTE
from life_pages import LIFE_PAGES
from map_rows import Entry
from park_pages import STREET_VIEWS
from pixels import draw_thing
from shop_things import SHOPS, THANKS, THINGS, looks_of, part_of
from your_book_pages import BOOK_PAGES

# The only pages where the picture has the names of your goals on it
GOAL_VIEWS = ("goals", "goal", "step ideas", "edit goal", "link goal")
SHORT_NOTE = 160  # letters
LIST = 129  # how tall the list in a shop is
ROW = 29  # and one line in it

# What he says under a present, once he has had it for a while
KEPT = "I've still got it. I look at it when it's raining."


def coin_icon(painter):
    painter.translate(1, 1)
    draw_thing(painter, shop_art.COIN, 2)


def in_coins(number):
    return "1 coin" if number == 1 else f"{number} coins"


class ShopPages(BookPages):
    """MapWindow is built on top of this, so "self" is the window."""

    # --- The street ---

    def show_the_right_picture(self):
        """The street when you're shopping, or his world. Otherwise, your month."""
        is_world = self.view == "world"
        if is_world:
            self.show_where_he_is()
        is_above = self.from_above and self.is_outdoors()
        if is_above:
            self.show_from_above()
        is_street = self.view in STREET_VIEWS and not is_above
        is_park = self.view == "park" and not is_above
        if is_park:
            self.ground.show_park()
        is_books = self.view in BOOK_PAGES
        is_note = self.view in LIFE_PAGES
        self.is_on_moon = self.is_on_moon and is_note
        is_home = self.view in ("home", "talk") or is_books or is_note
        is_home = is_home and not self.is_on_moon
        if is_home:
            thing = NOTE if is_note else self.at_home
            yours = ("books", "yours", self.your_book)
            self.house.show_house(yours if is_books else thing)
        if is_street:
            at = self.shop if self.view == "shops" else "home"
            if self.street.isHidden():  # if he's walking home, it's from the park
                self.street.put_him_at("park" if self.bound_for else at)
            at = self.bound_for or at
            self.street.show_street(at)
            if self.street.going_to != self.street.spot_of(at):
                self.street.walk_to(at)
        elif self.view not in STREET_VIEWS:
            self.bound_for = None
        is_days = self.tabs["day"].isChecked()
        if is_days:
            self.show_days()
        if self.is_on_moon:
            self.show_sky()
        self.sky.setVisible(self.is_on_moon)
        self.land.shows_names = self.view in GOAL_VIEWS
        self.days.setVisible(is_days)
        self.street.setVisible(is_street)
        self.world.setVisible(is_world)
        self.ground.setVisible(is_park)
        self.above.setVisible(is_above)
        self.house.setVisible(is_home)
        others = (is_street, is_park, is_above, is_world, is_home, is_days)
        self.land.setVisible(not any(others) and not self.is_on_moon)
        self.land.update()

    def click_moon(self):
        self.is_on_moon = True
        self.look_at("life")
        self.say("on the moon")

    def show_sky(self):
        signs = []
        for goal in goals.life_goals():
            years = goals.years_for(goal["id"])
            pieces = [p for year in years for p in goals.pieces_of(year["id"])]
            done, total = goals.count(pieces)
            signs.append((goal["id"], goal["name"], done / total if total else 0))
        self.sky.show_signs(signs, self.life_open)

    def go_to_shop(self, shop):
        if shop == "home":
            self.walk_home()
            return
        self.bound_for = None
        self.shop = shop
        self.item = 0
        if self.view == "shops":
            self.scrolled = 0
            self.refresh()
            self.read_item(0)
        else:
            self.look_at("shops")

    def show_coins(self):
        """How many you have, on the button at the top."""
        have = coins.have()
        words = in_coins(have)
        if have > self.coins_shown:
            words = f"{words} (+{have - self.coins_shown})"
            self.coin_timer.start(6000)
        elif have == self.coins_shown and self.coin_timer.isActive():
            return  # you're still being told about the last ones
        self.coins_shown = have
        self.coin_button.setText(words)

    def stop_counting(self):
        self.coin_button.setText(in_coins(self.coins_shown))

    # --- A shop ---

    def for_sale(self):
        """The things in this shop, by name."""
        return [name for name, thing in THINGS.items() if thing["shop"] == self.shop]

    def show_shops(self):
        for_sale = self.for_sale()
        self.add_words(SHOPS[self.shop]["words"])
        rows = []
        for number, name in enumerate(for_sale):
            side = in_coins(THINGS[name]["price"])
            if self.shop != "treats" and coins.owns(name):
                side = "wearing" if coins.is_wearing(name) else "his"
            row = Entry(THINGS[name]["name"], side, number == self.item)
            row.picked.connect(lambda number=number: self.read_item(number))
            rows.append(row)
        self.add_scroll(rows, LIST)
        name = for_sale[self.item]
        price = THINGS[name]["price"]
        short = price - coins.have()
        if self.shop != "treats" and coins.owns(name):
            if part_of(name):
                words = "Take it off" if coins.is_wearing(name) else "Put it on him"
                change = (words, lambda: self.change_clothes(name))
                self.add_buttons(change, yellow=True)
            else:
                self.add_buttons(("It's in his home", lambda: self.look_at("home")))
        elif short > 0:
            words = f"{in_coins(short)} to go"
            self.add_buttons((words, lambda: self.say("not enough coins")))
        else:
            words = f"Buy it for him ({price})"
            self.add_buttons((words, lambda: self.buy(name)), yellow=True)
        doors = [
            (what["door"], lambda shop=shop: self.go_to_shop(shop))
            for shop, what in SHOPS.items()
        ]
        self.add_buttons(*doors)
        self.add_buttons(("How coins are earned >", self.explain_coins))

    def explain_coins(self):
        titles = [title for title, _ in about.SECTIONS]
        self.section = titles.index(about.HOW_COINS_WORK)
        self.look_at("about")

    def read_item(self, number):
        self.item = max(0, min(number, len(self.for_sale()) - 1))
        top = self.item * ROW  # scroll, if it's above or below what you can see
        self.scrolled = max(top + ROW - LIST, min(self.scrolled, top))
        name = self.for_sale()[self.item]
        thing = THINGS[name]
        page = {"kind": "for sale", "title": thing["name"], "text": thing["words"]}
        self.show_page({**page, **looks_of(thing)}, slowly=False)

    def buy(self, name):
        tag = coins.buy(name)
        if tag is None:
            self.say("not enough coins")
            return
        if THINGS[name]["shop"] == "treats":
            self.refresh()  # it's gone already, so there's nothing to write on
        else:
            self.bought = tag
            self.look_at("why")
        self.street.celebrate()
        self.words.setText(THANKS[THINGS[name]["shop"]])
        self.changed.emit()

    def change_clothes(self, name):
        coins.wear(name)
        self.say("dressed" if coins.is_wearing(name) else "undressed")
        self.refresh()
        self.changed.emit()

    # --- Why you gave it to him ---

    def bought_thing(self):
        found = [t for t in coins.read()["things"] if t.get("id") == self.bought]
        return found[0] if found else None

    def show_why(self):
        name = THINGS[self.bought_thing()["thing"]]["name"]
        self.add_title(name)
        self.add_words(
            "Is it for a reason? A good day, a big day, or a day you got through. "
            "Write it down, and he'll keep it. You don't have to."
        )
        self.add_field("Because...", self.add_why, longest=SHORT_NOTE)
        self.add_buttons(("No reason. Just because", self.finish_why), yellow=True)

    def read_why(self):
        thing = THINGS[self.bought_thing()["thing"]]
        text = THANKS[thing["shop"]]
        page = {"kind": "given", "title": thing["name"], "text": text}
        self.show_page({**page, **looks_of(thing)}, slowly=True)

    def add_why(self, words):
        coins.write_note(self.bought, words)
        self.look_at("presents")
        self.say("kept your note")
        return True

    def finish_why(self):
        self.look_at("shops")

    # --- Presents, both ways ---

    def presents(self):
        """His gifts to you and yours to him, newest first."""
        mine = [("from him", *gift) for gift in coins.gifts()][::-1]
        his = [("from you", THINGS[t["thing"]], t) for t in coins.given()]
        both = mine + his

        def day(present):
            note = present[2]
            return note.get("opened") or note.get("day") or "9"  # wrapped ones first

        return sorted(both, key=day, reverse=True)

    def show_presents(self):
        rows = []
        if coins.has_gift():
            self.add_words("There's something on the step. It's got your name on it.")
            first = [("Unwrap it", self.unwrap)]
        else:
            self.add_words("His front door, and everything you've given each other.")
            first = []
        self.add_buttons(
            *first,
            ("Go inside", self.walk_home),
            ("The park >", self.to_park),
            yellow=True,
        )
        for number, (who, what, note) in enumerate(self.presents()):
            is_wrapped = who == "from him" and not note.get("opened")
            if is_wrapped:
                row = Entry("A present for you", "open me", number == self.present)
                row.picked.connect(self.unwrap)
            else:
                side = "to you" if who == "from him" else "to him"
                row = Entry(what["name"], side, number == self.present)
                row.picked.connect(lambda number=number: self.read_present(number))
            rows.append(row)
        self.add_scroll(rows, 208)

    def read_present(self, number, slowly=False):
        presents = self.presents()
        if not presents:
            text = "Nothing here yet. There's one for you at the end of every week. "
            text += "Whatever you buy for him in the shops turns up here too."
            self.show_page({"kind": "no gifts", "title": "Gifts", "text": text}, False)
            return
        self.present = max(0, min(number, len(presents) - 1))
        who, what, note = presents[self.present]
        if who == "from him" and not note.get("opened"):
            text = "It's wrapped, so I can't tell you what it is. I know what it is."
            page = {"kind": "gift", "title": "For you", "text": text}
            page["picture"] = shop_art.WRAPPED
        elif who == "from him":
            day = diary.in_full(note["opened"])
            text = f"{what['words']}\n\n{day}."
            page = {"kind": "gift", "title": what["name"], "text": text}
            page["picture"] = what["picture"]
        else:
            why = note.get("note")
            why = f"You wrote: \"{why}\"" if why else "You didn't need a reason."
            text = f"You gave me this. {diary.in_full(note['day'])}.\n\n{why}\n\n{KEPT}"
            page = {"kind": "given", "title": what["name"], "text": text}
            page.update(looks_of(what))
        self.show_page(page, slowly)

    def unwrap(self):
        coins.open_gift()
        self.refresh()
        self.street.celebrate()
        newest = [
            number
            for number, (who, _, note) in enumerate(self.presents())
            if who == "from him" and note.get("opened") == habits.today()
        ]
        self.read_present(newest[0] if newest else 0, slowly=True)
        self.say("unwrapped")
        QTimer.singleShot(0, self, self.changed.emit)
