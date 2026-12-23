"""What's in his house: the things he had already, and everything you gave him.

house_map.py draws it, and house_pages.py shows the list and the page beside it.
"""

import adventure
import coins
import reading
from shop_things import THINGS

# The corners of his house, from left to right: where each begins, and how wide it is
CORNERS = {
    "bed": ("Bed", 0, 46),
    "books": ("Books", 46, 38),
    "clothes": ("Clothes", 84, 48),
    "jewels": ("Jewels", 132, 42),
    "souvenirs": ("Souvenirs", 174, 68),
    "plants": ("Plants", 242, 34),
}

# These were here before you met him. "at" is where to click: left, top, wide, tall
HIS_OWN = {
    "bed": {
        "corner": "bed",
        "name": "My bed",
        "at": (2, 46, 42, 30),
        "words": "It's a king size. I'm not a king. The bed doesn't know, and we've "
        "both been sleeping very well.\n\n"
        "There's a dip in the middle in the shape of me. I didn't plan it. It's my "
        "best work.",
    },
    "window": {
        "corner": "bed",
        "name": "The window",
        "at": (4, 12, 22, 24),
        "words": "It shows whatever it's doing outside, at your end. If it's dark for "
        "you, it's dark for me.\n\n"
        "I like that we've got the same sky. It's the only thing in here I didn't "
        "have to carry up the stairs.",
    },
    "portrait": {
        "corner": "bed",
        "name": "A portrait of a stranger",
        "at": (29, 14, 15, 18),
        "words": "People ask if it's me. It isn't. He's got a completely different "
        "scarf.\n\n"
        "I found him at a jumble sale, and he looked like he needed somewhere to be. "
        "We nod in the mornings.",
    },
    "bookcase": {
        "corner": "books",
        "name": "My own books",
        "at": (48, 60, 34, 16),
        "words": "The top shelves are yours. I've dusted them. The bottom one's "
        "mine.\n\n"
        "All seven are called \"My Memoirs, Volume One\".\n\n"
        "I start a new one whenever I change my mind about the beginning. In this "
        "one I'm born during a storm. In the one before, it's a Tuesday.",
    },
    "hooks": {
        "corner": "clothes",
        "name": "The hooks",
        "at": (86, 10, 44, 3),
        "words": "Six hooks for hats, and a rail for scarves. If a hook's empty, I'm "
        "either wearing it or dreaming about it.\n\n"
        "I dress the hooks before guests come. They like to feel included.",
    },
    "case": {
        "corner": "jewels",
        "name": "The glass case",
        "at": (134, 16, 38, 60),
        "words": "It has a lock. The key's in the lock. I don't want to keep anybody "
        "out. I want them to hesitate.\n\n"
        "At night there's a small light on in it. I say it's for burglars. It's for "
        "me.",
    },
    "fire": {
        "corner": "souvenirs",
        "name": "The fire",
        "at": (194, 50, 28, 26),
        "words": "It's always the right amount of warm. I asked the landlord how. He "
        "said, \"What landlord?\"\n\n"
        "So that's two things I don't ask about.",
    },
    "trombone": {
        "corner": "plants",
        "name": "A stand for a trombone",
        "at": (246, 58, 12, 18),
        "words": "I bought the stand first, to see how I'd feel. I feel wonderful. The "
        "neighbours brought me a cake.\n\n"
        "I haven't told them that I'm still saving up.",
    },
    "toaster": {
        "corner": "plants",
        "name": "The good toaster",
        "at": (260, 62, 14, 14),
        "words": "It only does one side. You have to talk to it while it does the "
        "other.\n\n"
        "People say I should get a new one. People say that about everything. "
        "It's had a hard life, and it's trying.",
    },
}

EMPTY = {
    "clothes": "Nothing on the hooks yet",
    "jewels": "Nothing in the case yet",
    "souvenirs": "Nothing from my trips yet",
    "plants": "Nothing green yet",
}


def is_book(name):
    """The shelves are for your books. The ones you gave him are under his bed."""
    return THINGS[name]["shop"] == "books"


def corner_of(name):
    """Which corner something from the shops lives in."""
    return "bed" if is_book(name) else THINGS[name]["shop"]


def from_you():
    """What you gave him, by corner, in the order that you gave it."""
    found = {corner: [] for corner in CORNERS}
    for thing in reversed(coins.given()):
        name = thing["thing"]
        if name not in found[corner_of(name)]:
            found[corner_of(name)].append(name)
    return found


def note_on(name):
    """When you gave it to him, and why."""
    return next((t for t in coins.given() if t["thing"] == name), None)


def souvenirs():
    return [thing for thing, _ in adventure.shelf()]


def everything():
    """All of it, from left to right: the corner, the kind, and its name or number."""
    given = from_you()
    found = []
    for corner in CORNERS:
        his = [name for name, thing in HIS_OWN.items() if thing["corner"] == corner]
        found += [(corner, "his", name) for name in his]
        if corner == "souvenirs":
            count = len(souvenirs())
            found += [(corner, "souvenir", number) for number in range(count)]
        found += [(corner, "from you", name) for name in given[corner]]
    return found


def is_reading(name):
    """The one he's in the middle of is on his bed."""
    return name == reading.reading_now()
