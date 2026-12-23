"""The pages for the street outside his door, and for the park."""

from urllib.parse import quote

from PySide6.QtCore import QUrl
from PySide6.QtGui import QDesktopServices

import coins
import park
from bubble import WIKIPEDIA
from map_rows import Entry
from park_friends import FRIENDS, THINGS_TO_DO
from shop_things import SHOPS

STREET_VIEWS = ("shops", "presents", "why", "outside")
LIST = 176  # how tall the list in the park is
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
        (self.above if self.from_above else self.ground).go_to(name)
        if name in FRIENDS:
            self.chat = park.chat(name)
            self.park_page = len(self.park_pages()) - 1
            if park.fact_today(name):
                self.park_page -= 1  # the chat is before today's fact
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
        pages = [
            {"kind": "fact", "title": title, "text": fact["text"], "fact": fact}
            for fact in park.told_by(who)
            if fact != today
        ]
        name = f"{friend['name']}, {friend['is']}"
        chat = "\n\n".join(self.chat.split("\n"))
        pages.append({"kind": "park", "title": name, "text": chat})
        if today:
            page = {"kind": "fact", "title": title, "text": today["text"]}
            pages.append({**page, "fact": today})
        return pages

    def read_park(self, number=0, slowly=False):
        if self.in_park in FRIENDS:
            pages = self.park_pages()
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
        return 0, 0

    def ask_for_fact(self):
        """Every friend has one new fact a day, and it pays for the first time."""
        who = self.in_park
        park.tell_fact(who)
        coins.pay_for_talk(who)
        self.show_the_right_picture()
        self.read_park(len(self.park_pages()) - 1, slowly=True)
        is_all = len(park.talked_today()) == len(FRIENDS)
        self.say("everybody talked" if is_all else "learned something")
        self.show_coins()
        if is_all:
            (self.above if self.from_above else self.ground).celebrate()

    def show_park(self):
        talked = park.talked_today()
        rows = [self.heading("Friends. One new fact each, every day")]
        for who, friend in FRIENDS.items():
            side = "talked" if who in talked else friend["theme"].removeprefix("the ")
            name = f"{friend['name']}, {friend['is']}"
            row = Entry(name, side, who == self.in_park)
            row.picked.connect(lambda who=who: self.go_to_friend(who))
            rows.append(row)
        self.add_scroll(rows, LIST)
        things = [
            (thing["button"], lambda what=what: self.go_to_friend(what))
            for what, thing in THINGS_TO_DO.items()
        ]
        self.add_buttons(*things)
        if self.in_park in FRIENDS:
            self.add_friend_buttons()
        self.add_buttons(("Walk home", self.leave_park), ("Shops >", self.to_shops))

    def add_friend_buttons(self):
        pages = self.park_pages()
        page = pages[min(self.park_page, len(pages) - 1)]
        if "fact" in page:
            name = page["fact"]["look up"]
            self.add_buttons(("Read more about it", lambda: self.look_up(name)))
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
