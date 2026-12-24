"""The page with all your goals on one tree, and the page that asks what one is for.

The tree is worked out in chain.py, and drawn in chain_picture.py.
"""

import about_you
import chain
import goals
import habits
from calendar_pages import tick_icon
from chain_picture import Branch
from map_rows import Entry

EXAMPLES = {
    "life": "a home by the sea",
    "year": "save for the deposit",
    "month": "open a savings account",
    "week": "compare three banks",
    "day": "call the bank 3pm",
}
FRESH = (
    "This puts all of your goals and tasks in the drawer, together. Then the tree's "
    "empty, and you begin again from the top.\n\n"
    "Your habits stay. So do your coins, your lanterns, the days you've already had, "
    "and me.\n\n"
    "Nothing's deleted. If you change your mind, open \"Put away\", and one click "
    "brings all of it back."
)
EMPTY = (
    "Start at the top: one thing you want from life. Then break it down with the "
    "buttons on the right."
)
HOW = (
    "Click + to break a goal into something smaller. Click a name to change it, or "
    "what it's for."
)
LOOSE = "On their own. That's fine, or click \"what for?\" to put one under a goal"


class ChainPages:
    """MapWindow is built on top of this, so "self" is the window."""

    # --- All your goals ---

    def show_chain(self):
        lines = chain.tree(self.chain_only, self.folded)
        if self.chain_only and (not lines or lines[0]["id"] != self.chain_only):
            self.chain_only = None  # you've put it away
        found = chain.everything()
        ticked = habits.done_on(habits.today())
        has_life = any(line["level"] == "life" for line in lines)
        if not has_life and self.adding is None:
            self.adding = ("life", None)
        level, up = self.adding or (None, None)
        rows = [] if has_life else [self.wide_words(EMPTY)]
        if level == "life":
            rows.append(self.adding_row(level, up, 0))
        was_loose = False
        for line in lines:
            is_loose = line["depth"] == 0 and line["level"] != "life"
            if is_loose and not was_loose and not self.chain_only:
                rows.append(self.wide_words(LOOSE))
                was_loose = True
            is_ticked = bool(line["done"]) or line["name"] in ticked
            is_ticked = is_ticked if line["level"] == "habit" else bool(line["done"])
            numbers = chain.count(line["id"], found=found)
            row = Branch(line, numbers, line["id"] in self.folded, is_ticked)
            row.folded.connect(self.fold)
            row.ticked.connect(self.tick_branch)
            row.opened.connect(self.open_branch)
            row.asked.connect(lambda tag: self.ask_what_for(tag, "chain"))
            row.added.connect(self.start_adding)
            rows.append(row)
            if up == line["id"]:
                rows.append(self.adding_row(level, up, line["depth"] + 1))
        if self.chain_only:
            self.rows.addWidget(self.wide_words("Only this goal, and what helps it."))
        elif has_life:
            self.rows.addWidget(self.wide_words(HOW))
        self.add_scroll(rows, self.tree_height(), wide=True)
        self.add_chain_buttons(lines)
        self.stairs.show_stairs()

    def tree_height(self):
        return self.whole.height() - 24 - 42

    def wide_words(self, words):
        label = self.heading(words)
        label.setFixedWidth(self.whole.width() - 12)
        return label

    def add_chain_buttons(self, lines):
        buttons = []
        if self.chain_only:
            buttons.append(("< All goals", self.see_all_goals))
        else:
            buttons.append(("+ Life goal", lambda: self.start_adding(None)))
        if any(line["kids"] for line in lines):
            is_open = not self.folded
            words = "Fold it up" if is_open else "Open it all"
            buttons.append((words, lambda: self.fold_all(is_open)))
        if not self.chain_only:
            buttons += self.away_button()
            if lines:
                buttons.append(("Start fresh", lambda: self.look_at("fresh")))
        self.add_buttons(*buttons, yellow=True)

    def adding_row(self, level, up, depth):
        """A box to type in, right where the new goal will be."""
        example = f"A {chain.WORDS[level]}. Such as: {EXAMPLES[level]}"
        row = self.make_field(
            example, lambda name: self.add_branch(level, name, up), box=f"{level} {up}"
        )
        row.setFixedWidth(self.whole.width() - 20)
        row.layout().setContentsMargins(22 + depth * 24, 2, 0, 2)
        return row

    def start_adding(self, up):
        """You clicked the + of a goal. Click it again, and the box goes away."""
        level = chain.below(chain.everything()[up]["level"]) if up else "life"
        self.adding = None if self.adding == (level, up) else (level, up)
        self.folded.discard(up)
        self.keep_folded()
        self.stairs.visit(level)
        self.refresh()

    def add_branch(self, level, name, up):
        tag = chain.add(level, name, up)
        if tag is None:
            full = {"life": "note", "year": "big", "month": "map", "week": "week"}
            self.say(f"{full[level]} is full")
            return None
        self.say("new branch")
        self.refresh()  # the box stays, because there may be another one
        self.tell_the_others()
        return tag

    def fold(self, tag):
        self.folded ^= {tag}
        self.keep_folded()
        self.refresh()

    def fold_all(self, is_open):
        lines = chain.tree(self.chain_only)
        with_kids = {line["id"] for line in lines if line["kids"]}
        self.folded = with_kids if is_open else set()
        self.keep_folded()
        self.refresh()

    def tick_branch(self, tag):
        if tag.startswith(chain.HABIT):
            self.tick_for_today(tag.removeprefix(chain.HABIT))
        else:
            self.tick_step(tag)

    def open_branch(self, tag):
        """Click a name to see that goal on its own page, or to change it."""
        thing = chain.everything()[tag]
        level = thing["level"]
        if level == "life":
            self.life_open = tag
            self.look_at("life")
        elif level == "year":
            self.open_big(tag)
        elif level == "month" and thing["item"].get("waiting"):
            self.open_waiting(tag)
        elif level == "month":
            self.choose(tag)
        else:
            self.ask_what_for(tag, "chain")

    def open_stair(self, level):
        pages = {"life": "life", "year": "big", "month": "goals", "week": "week"}
        if level == "day":
            self.open_today()
        else:
            self.look_at(pages[level])

    def open_tree(self, only=None):
        """The whole tree, or one goal with everything that helps it."""
        self.chain_only = only
        self.folded.discard(only)
        self.adding = None
        self.look_at("chain")

    def see_all_goals(self):
        self.chain_only = self.adding = None
        self.refresh()

    # --- Starting again ---

    def show_fresh(self):
        self.add_words("Begin again, with an empty tree?")
        self.add_buttons(("Yes, start fresh", self.start_fresh), yellow=True)
        self.add_buttons(("No, keep everything", lambda: self.look_at("chain")))

    def read_fresh(self):
        page = {"kind": "fresh", "title": "Start fresh", "text": FRESH}
        self.show_page(page, slowly=False)

    def start_fresh(self):
        goals.start_fresh()
        self.open_tree()
        self.trail = []
        self.say("fresh start")
        self.tell_the_others()

    def undo_fresh(self, stamp):
        is_all_back = goals.undo_fresh(stamp)
        self.open_tree()
        self.say("back again" if is_all_back else "no room")
        self.tell_the_others()

    # --- What is it for? ---

    def ask_if_useful(self, tag, then):
        """After you add something. If there's nothing bigger yet, don't ask."""
        if chain.choices(chain.everything()[tag]["level"], but=tag):
            self.ask_what_for(tag, then)
        else:
            self.refresh()

    def ask_habit_goal(self, name, then):
        self.ask_what_for(chain.HABIT + name, then)

    def ask_what_for(self, tag, then):
        self.linking, self.after_linking = tag, then
        self.link_next = None  # a bigger goal that you add on that page
        self.look_at("link")

    def linked_thing(self):
        """What you're asking about. A new habit isn't on the tree yet."""
        if self.linking and self.linking.startswith(chain.HABIT):
            name = self.linking.removeprefix(chain.HABIT)
            mine = about_you.read().get("habits") or []
            return {"name": name, "level": "habit"} if name in mine else None
        return chain.everything().get(self.linking)

    def show_link(self):
        """Tick the bigger goals that it helps. The nearest ones come first."""
        thing, tag = self.linked_thing(), self.linking
        level = thing["level"]
        is_step = level in ("week", "day")
        if is_step:
            self.add_edit(tag, thing["name"])
        else:
            self.add_title(thing["name"])
        self.add_words(f"A {chain.WORDS[level]}. What is it for? Tick one, or none.")
        linked = [goal["id"] for goal in chain.for_what(tag)]
        rows, now = [], None
        for goal in chain.choices(level, but=tag):
            if goal["level"] != now:
                now = goal["level"]
                rows.append(self.heading(chain.HEADINGS[now]))
            is_linked = goal["id"] in linked
            tags = [t for t in linked if t != goal["id"]]
            tags = tags if is_linked else [*tags, goal["id"]]
            row = Entry(goal["name"], goal["about"], is_linked, tick_icon(is_linked))
            row.picked.connect(lambda tags=tags: self.link_to(tags))
            rows.append(row)
        row = Entry("None. It stands on its own", "", not linked, tick_icon(not linked))
        row.picked.connect(lambda: self.link_to([]))
        rows.append(row)
        self.add_scroll(rows, 158)
        bigger = chain.LEVELS[chain.size_of(level) - 1]
        example = f"Or add a new {chain.WORDS[bigger]}"
        self.add_field(example, lambda name: self.add_bigger(bigger, name), box=tag)
        buttons = [("Done", self.finish_linking)]
        if is_step:
            buttons += self.buttons_for_task(tag)
            buttons.append(("Put away", self.put_away_linked))
        self.add_buttons(*buttons, yellow=True)

    def link_to(self, tags):
        if len(tags) > goals.MOST_LINKS:
            self.say("three is plenty")
            return
        chain.link(self.linking, tags)
        self.refresh()
        self.tell_the_others()

    def add_bigger(self, level, name):
        """The goal it's for wasn't there yet. Now it is, and it's ticked."""
        linked = [goal["id"] for goal in chain.for_what(self.linking)]
        tag = self.add_branch(level, name, None)
        if tag and len(linked) >= goals.MOST_LINKS:
            self.say("three is plenty")
        elif tag:
            self.link_to([*linked, tag])
            self.link_next = tag
        return tag

    def finish_linking(self):
        """If you added a bigger goal, he asks what that one's for as well."""
        new, then = self.link_next, self.after_linking
        thing = chain.everything().get(new)
        if thing and not thing["for"] and chain.choices(thing["level"], but=new):
            self.ask_what_for(new, then)
        else:
            self.look_at(then)

    def put_away_linked(self):
        self.put_away(self.linking, self.after_linking)

    def for_words(self, goal):
        """Such as "for: Write a book", or "for: Write a book + 1 more"."""
        names = [bigger["name"] for bigger in chain.for_what(goal["id"])]
        more = f" + {len(names) - 1} more" if len(names) > 1 else ""
        return f"for: {names[0]}{more}" if names else ""
