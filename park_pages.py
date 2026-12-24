"""The pages for the street outside his door, and for the park."""

from urllib.parse import quote

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

import coins
import park
from fact_cards import CARDS
from bubble import WIKIPEDIA
from map_rows import Entry
from park_friends import FRIENDS, THINGS_TO_DO
from shop_things import SHOPS

STREET_VIEWS = ("shops", "presents", "why", "outside")
LIST = 176  # how tall the list in the park is
ONE_MORE = 36  # how much shorter, when there's one more row of buttons
WELCOME = (
    "Everybody's here. Nobody planned it. That's what makes it a park.\n\n"
    "Click a friend, and I'll walk over. We talk, and then you get to ask for a fact. "
    "You can see what each of them knows about. That's what the hats are for.\n\n"
    "The tree stumps are free seats. Somebody's coming. I don't know who. I've dusted."
)
OUTSIDE = (
    "Fresh air. I've got my scarf. I've got my leaf. I'm ready for nearly "
    "everything.\n\n"
    "The shops are that way. The park's past the shops, over the bridge. Click where "
    "you want to go, and I'll walk. Click again if you're in a hurry. I'm not."
)


class ParkPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- Walking home, and out again ---

    def is_outdoors(self):
        return self.view in (*STREET_VIEWS, "park")

    def turn_view(self):
        """From above, or from the front. He stays where he is."""
        self.from_above = not self.from_above
        self.remember_view(self.from_above)
        if self.from_above:
            self.above.put_him_at(self.where_he_goes())
            self.above.start_doing()
        elif self.view == "park":
            self.ground.put_him_at(self.in_park or "gate")
            self.ground.chosen = self.in_park
            self.ground.start_doing()
        else:
            self.street.put_him_at(self.where_he_goes())
        self.refresh()
        if self.bound_for:  # he was on his way, so now he's there
            self.has_arrived()

    def show_new_view(self):
        if not self.from_above:
            self.turn_view()

    def where_he_goes(self):
        """Where he should be, or be on his way to, on the page that's open."""
        if self.view == "park":
            return self.in_park or "gate"
        return self.bound_for or (self.shop if self.view == "shops" else "home")

    def show_from_above(self):
        """He walks there from wherever he was, unless he was indoors."""
        if not self.house.isHidden():
            self.above.put_him_at("home")
        to = self.where_he_goes()
        self.above.show_map(to)
        self.above.walk_to("gate" if to == "park" else to)

    def go_from_above(self, name):
        """You clicked something in the picture from above."""
        if self.above.is_walking() and name == self.above.chosen:
            self.above.hurry()
        elif name == "home":
            self.walk_home()
        elif name in SHOPS:
            self.go_to_shop(name)
        elif name == "park":
            self.to_park()
        else:
            if self.view != "park":
                self.look_at("park")
            self.go_to_friend(name)

    def walk_home(self):
        """He walks to his front door, and then goes in. Click again to skip it."""
        street = self.above if self.from_above else self.street
        if self.bound_for == "home" and street.is_walking():
            street.put_him_at("home")
            street.go_in()
            return
        self.bound_for = "home"
        if self.view not in STREET_VIEWS:
            self.look_at("outside")
        else:
            self.show_the_right_picture()
        if not street.is_walking():
            street.go_in()

    def go_outside(self):
        """He stands outside his door, until you say where to go."""
        self.bound_for = None
        self.look_at("outside")

    def to_park(self):
        """Past the shops, and over the bridge. Click again to skip the walk."""
        if self.view not in STREET_VIEWS or self.bound_for == "park":
            self.look_at("park")
            return
        self.bound_for = "park"
        self.show_the_right_picture()

    def has_arrived(self):
        """He's walked to where he was going in the street."""
        if self.bound_for == "home":
            (self.above if self.from_above else self.street).go_in()
        elif self.bound_for == "park":
            self.look_at("park")

    def is_inside(self):
        """The door has shut behind him."""
        if self.bound_for != "home":
            return  # you changed your mind on the doorstep
        self.bound_for = None
        has_present = coins.has_gift() and self.view != "presents"
        self.look_at("presents" if has_present else "home")

    def show_outside(self):
        self.add_words("Outside his front door. Where to?")
        rows = []
        for shop, what in SHOPS.items():
            row = Entry(what["name"], "shop", False)
            row.picked.connect(lambda shop=shop: self.go_to_shop(shop))
            rows.append(row)
        row = Entry("The park", "friends", False)
        row.picked.connect(self.to_park)
        rows.insert(0, row)
        self.add_scroll(rows, 196)
        self.add_buttons(("Go inside", self.walk_home), yellow=True)

    def read_outside(self):
        page = {"kind": "outside", "title": "His front door", "text": OUTSIDE}
        self.show_page(page, slowly=False)

    # --- The park ---

    def go_to_friend(self, name):
        """You clicked a friend, a thing to play on, or the gate."""
        if name == "out":
            self.leave_park()
            return
        self.in_park = name
        self.is_turned = False  # which side of a flashcard you see
        (self.above if self.from_above else self.ground).go_to(name)
        if name in FRIENDS:
            self.chat = park.chat(name)
            self.park_page = len(self.park_pages()) - 1
            if park.fact_today(name) and not park.is_waiting(name):
                self.park_page -= 1  # the chat is before today's fact
        elif name == "chest":
            self.park_page = 0
        self.read_park(self.park_page, slowly=True)

    def leave_park(self):
        """Out of the gate, and home."""
        self.in_park = None
        if self.from_above:
            self.walk_home()
            return
        self.ground.go_to("out")
        self.show_side()
        if not self.ground.is_walking():  # he hadn't come in yet
            self.has_left_park()

    def has_left_park(self):
        if self.view == "park" and self.ground.chosen == "out":
            self.bound_for = "home"
            self.look_at("outside")

    def park_pages(self):
        """What this friend has told you: the old facts, today's chat, today's fact."""
        who = self.in_park
        friend = FRIENDS[who]
        today = park.fact_today(who)
        title = f"{friend['name']} knows about {friend['theme']}"
        old = [fact for fact in park.told_by(who) if fact != today]
        pages = [fact_page(title, fact) for fact in old]
        name = f"{friend['name']}, {friend['is']}"
        chat = "\n\n".join(self.chat.split("\n"))
        pages.append({"kind": "park", "title": name, "text": chat})
        if today and park.is_waiting(who):
            text = f"{CARDS[today['look up']][0]}\n\nHave a guess, on the left. It's "
            text += "the same coin if you're wrong."
            pages.append({"kind": "guess", "title": title, "text": text})
        elif today:
            pages.append(fact_page(title, today, park.was_right(who)))
        return pages

    def chest_pages(self):
        """The cards you've kept. The front is the question, the back is the answer."""
        pages = []
        for name in park.saved():
            question, (answer, _), point = CARDS[name]
            who = FRIENDS[park.who_knows(name)]
            page = {"kind": "flashcard", "title": f"{who['name']}'s card", "card": name}
            text = f"{question}\n\n\nSay it out loud, then turn it over."
            if self.is_turned:
                fact = park.find_fact(park.who_knows(name), name)
                text = f"{answer}.\n\n{fact['text']}"
                page["point"] = point
            pages.append({**page, "text": text})
        return pages

    def read_park(self, number=0, slowly=False):
        if self.in_park in FRIENDS:
            pages = self.park_pages()
            self.park_page = max(0, min(number, len(pages) - 1))
            page = pages[self.park_page]
        elif self.in_park == "chest" and park.saved():
            pages = self.chest_pages()
            self.park_page = max(0, min(number, len(pages) - 1))
            page = pages[self.park_page]
        elif self.in_park:
            thing = THINGS_TO_DO[self.in_park]
            page = {"kind": "park", "title": thing["name"], "text": thing["text"]}
        else:
            page = {"kind": "park", "title": "The park", "text": WELCOME}
        self.show_page(page, slowly)

    def place_in_park(self):
        if self.in_park in FRIENDS:
            return self.park_page + 1, len(self.park_pages())
        if self.in_park == "chest":
            return self.park_page + 1 if park.saved() else 0, len(park.saved())
        return 0, 0

    def ask_for_fact(self):
        """Every friend has one new fact a day. You get to guess first."""
        park.tell_fact(self.in_park)
        self.read_park(len(self.park_pages()) - 1, slowly=True)
        self.show_side()
        self.say("guess first")

    def make_guess(self, answer):
        """Right or wrong, it pays the same. It's the asking that counts."""
        who = self.in_park
        park.guess(who, answer)
        coins.pay_for_talk(who)
        self.show_the_right_picture()
        self.read_park(len(self.park_pages()) - 1, slowly=True)
        is_all = len(park.talked_today()) == len(FRIENDS)
        self.say("everybody talked" if is_all else "learned something")
        self.show_coins()
        if is_all:
            (self.above if self.from_above else self.ground).celebrate()

    def keep_card(self, name):
        is_kept = park.keep(name)
        if self.in_park == "chest":
            self.is_turned = False
        self.read_park(self.park_page)
        self.show_side()
        self.say("card kept" if is_kept else "card taken out")

    def turn_over(self):
        self.is_turned = not self.is_turned
        self.read_park(self.park_page)
        self.show_side()

    def show_chest(self):
        """The cards on the left, with their questions. No answers. That's cheating."""
        cards = park.saved()
        count = "1 fact" if len(cards) == 1 else f"{len(cards)} facts"
        rows = [self.heading(f"Your treasure chest: {count}")]
        for number, name in enumerate(cards):
            theme = FRIENDS[park.who_knows(name)]["theme"].removeprefix("the ")
            row = Entry(CARDS[name][0], theme, number == self.park_page)
            row.picked.connect(lambda number=number: self.open_card(number))
            rows.append(row)
        self.add_scroll(rows, LIST)
        if cards:
            name = cards[min(self.park_page, len(cards) - 1)]
            words = "Front again" if self.is_turned else "Turn over"
            self.add_buttons(
                (words, self.turn_over),
                ("Read more", lambda: self.look_up(name)),
                ("Take it out", lambda: self.keep_card(name)),
                yellow=True,
            )
        friends = ("< Friends", self.leave_chest)
        self.add_buttons(friends, ("Walk home", self.leave_park))

    def open_card(self, number):
        self.is_turned = False
        self.read_park(number)
        self.show_side()

    def leave_chest(self):
        self.in_park = None
        self.read_park()
        self.show_side()

    def show_park(self):
        if self.in_park == "chest":
            self.show_chest()
            return
        talked = park.talked_today()
        rows = [self.heading("Friends. One new fact each, every day")]
        for who, friend in FRIENDS.items():
            side = "talked" if who in talked else friend["theme"].removeprefix("the ")
            name = f"{friend['name']}, {friend['is']}"
            row = Entry(name, side, who == self.in_park)
            row.picked.connect(lambda who=who: self.go_to_friend(who))
            rows.append(row)
        is_asked = self.in_park in FRIENDS and park.is_waiting(self.in_park)
        self.add_scroll(rows, LIST - ONE_MORE if is_asked else LIST)
        things = [
            (thing["button"], lambda what=what: self.go_to_friend(what))
            for what, thing in THINGS_TO_DO.items()
            if what != "chest"
        ]
        self.add_buttons(*things)
        if self.in_park in FRIENDS:
            self.add_friend_buttons()
        chest = f"Treasure chest ({len(park.saved())})"
        self.add_buttons(
            ("Walk home", self.leave_park),
            ("Shops >", self.to_shops),
            (chest, lambda: self.go_to_friend("chest")),
        )

    def add_friend_buttons(self):
        pages = self.park_pages()
        page = pages[min(self.park_page, len(pages) - 1)]
        if "fact" in page:
            name = page["fact"]["look up"]
            is_kept = name in park.saved()
            self.add_buttons(
                ("Kept" if is_kept else "Keep it", lambda: self.keep_card(name)),
                ("Read more about it", lambda: self.look_up(name)),
                yellow=not is_kept,
            )
        elif park.is_waiting(self.in_park):
            name = park.fact_today(self.in_park)["look up"]
            for answer in park.mixed_answers(name):
                self.add_buttons((answer, lambda a=answer: self.make_guess(a)))
        elif not park.fact_today(self.in_park):
            is_paid = len(park.talked_today()) < coins.TALKS_A_DAY
            words = "Tell me a fact (1 coin)" if is_paid else "Tell me a fact"
            self.add_buttons((words, self.ask_for_fact), yellow=True)
        else:
            last = len(pages) - 1
            again = ("Today's fact again", lambda: self.read_park(last))
            self.add_buttons(again)

    def look_up(self, name):
        QDesktopServices.openUrl(QUrl(WIKIPEDIA + quote(name)))
        self.say("off to the library")

    def to_shops(self):
        self.look_at("shops")

    def open_park(self):
        """He comes in through the gate, unless he's here already."""
        self.in_park = None
        self.ground.doing = None
        self.ground.chosen = None
        self.ground.put_him_at("out")
        self.ground.walk_to("gate")
        self.read_park()
        if self.from_above:
            self.show_from_above()


def fact_page(title, fact, was_right=None):
    """The fact, and the point of it. If you had to guess, it starts with that."""
    _, (answer, _), point = CARDS[fact["look up"]]
    text = fact["text"]
    if was_right is not None:
        verdict = "You guessed it" if was_right else "Not this time"
        text = f"{verdict}: {answer}.\n\n{text}"
    page = {"kind": "fact", "title": title, "text": text}
    return {**page, "point": point, "fact": fact}
