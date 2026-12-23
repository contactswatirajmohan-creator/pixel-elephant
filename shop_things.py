"""What the shops sell, and the gifts he has for you. Add your own!

Every thing has a name, a price in coins, a picture, and what he says about it.
"""

import jewel_art as jewels
import shop_art as art
from book_things import BOOKS

# What he can put on, one of each: on his head, round his neck, and so on
PARTS = ("hat", "scarf", "trunk", "ear", "eyes", "ankle", "tail", "nails")

SHOPS = {
    "treats": {
        "name": "Crumbs",
        "door": "Crumbs",
        "words": "A badger runs it. She says the hole in a doughnut is extra.",
    },
    "plants": {
        "name": "Roots",
        "door": "Roots",
        "words": "The plants here are listening. Say something nice on your way out.",
    },
    "clothes": {
        "name": "The Cloakroom",
        "door": "Cloakroom",
        "words": "Somebody left all this behind in 1974. They've stopped waiting.",
    },
    "jewels": {
        "name": "Glint",
        "door": "Jewels",
        "words": "A tortoise runs it. You'll have time to think about it.",
    },
}

THINGS = {
    # Treats: he eats them, so you can buy them again
    "bun": {
        "shop": "treats",
        "name": "An iced bun",
        "price": 4,
        "picture": art.BUN,
        "words": "Pink icing, one cherry. I'm told that you're meant to share these. "
        "I'm told a lot of things.",
    },
    "melon": {
        "shop": "treats",
        "name": "A slice of watermelon",
        "price": 5,
        "picture": art.MELON,
        "words": "It's mostly water, so it's really a drink. It has seeds, so it's "
        "really an activity. That's three things for the price of one.",
    },
    "peanuts": {
        "shop": "treats",
        "name": "A bag of peanuts",
        "price": 6,
        "picture": art.PEANUTS,
        "words": "Yes. I know. An elephant and peanuts. I've heard them all. Can I "
        "have the peanuts?",
    },
    "cocoa": {
        "shop": "treats",
        "name": "A cup of cocoa",
        "price": 7,
        "picture": art.COCOA,
        "words": "You hold it with both hands and look out of a window. That's not "
        "a drink. That's a personality.",
    },
    # Plants: they live by his front door
    "cactus": {
        "shop": "plants",
        "name": "A small cactus",
        "price": 12,
        "picture": art.CACTUS,
        "words": "It needs water twice a year and it doesn't like to be touched. "
        "We'd understand each other.",
    },
    "fern": {
        "shop": "plants",
        "name": "A fern with opinions",
        "price": 15,
        "picture": art.FERN,
        "words": "It leans towards people it approves of. Nobody knows what it's "
        "basing this on.",
    },
    "sunflower": {
        "shop": "plants",
        "name": "A sunflower",
        "price": 20,
        "picture": art.SUNFLOWER,
        "words": "It turns its whole head to look at the sun. Imagine being that "
        "honest about what you like.",
    },
    "lemon tree": {
        "shop": "plants",
        "name": "A lemon tree",
        "price": 35,
        "picture": art.LEMON_TREE,
        "words": "You have to wait years for a lemon. The man in the shop said "
        "\"think long term\", and then he looked at me for too long.",
    },
    # Clothes: he keeps them, and he can wear one hat and one scarf
    "strawberry": {
        "shop": "clothes",
        "name": "A strawberry scarf",
        "price": 15,
        "scarf": {"y": "#c8505a", "b": "#fdf8ec"},
        "words": "The bumblebee one is my work scarf. This one is for weekends, and "
        "for being looked at.",
    },
    "peppermint": {
        "shop": "clothes",
        "name": "A peppermint scarf",
        "price": 15,
        "scarf": {"y": "#9fd3c7", "b": "#2f6f86"},
        "words": "It makes me look like somebody who owns a boat. I'd never say that "
        "I own a boat. I'd let people wonder.",
    },
    "plum": {
        "shop": "clothes",
        "name": "A plum scarf",
        "price": 18,
        "scarf": {"y": "#b9a2dc", "b": "#5a3f8a"},
        "words": "For the theatre. I've never been to the theatre. It's a matter of "
        "being ready.",
    },
    "woolly": {
        "shop": "clothes",
        "name": "A woolly hat",
        "price": 20,
        "hat": art.WOOLLY,
        "words": "Hand-knitted, by somebody who'd only had an elephant described to "
        "them over the phone.",
    },
    "straw": {
        "shop": "clothes",
        "name": "A straw hat",
        "price": 22,
        "hat": art.STRAW,
        "words": "It says \"I'm on holiday\". It says it in December, too. It doesn't "
        "read the room.",
    },
    "mushroom": {
        "shop": "clothes",
        "name": "A mushroom hat",
        "price": 28,
        "hat": art.MUSHROOM,
        "words": "If I sit very still in a forest, I'm not there. I've tried it. "
        "Someone picnicked on me.",
    },
    "top hat": {
        "shop": "clothes",
        "name": "A top hat",
        "price": 35,
        "hat": art.TOP_HAT,
        "words": "For big occasions and small arguments. People agree with a top hat. "
        "They don't know that they're doing it.",
    },
    "wizard": {
        "shop": "clothes",
        "name": "A hat with a bend in it",
        "price": 40,
        "hat": art.WIZARD,
        "words": "The label only says \"previously owned, briefly\". It hums on "
        "Tuesdays. I haven't told the shop.",
    },
    "crown": {
        "shop": "clothes",
        "name": "A crown",
        "price": 60,
        "hat": art.CROWN,
        "words": "It isn't real gold. I'm not a real king. We've agreed not to bring "
        "it up.",
    },
    # Jewels: for every part of him. They cost a lot, so that they mean something
    "nails": {
        "shop": "jewels",
        "name": "Red nail varnish",
        "price": 80,
        "nails": {"w": "#e2607a"},
        "picture": jewels.VARNISH,
        "words": "I've got a lot of toes. It'll take a whole evening. Then I walk "
        "past people slowly, and I wait.",
    },
    "bow": {
        "shop": "jewels",
        "name": "A bow for his tail",
        "price": 90,
        "tail": jewels.BOW,
        "words": "I can't see it. I can only be told about it. So you'll have to say "
        "something. Regularly.",
    },
    "anklet": {
        "shop": "jewels",
        "name": "A gold anklet",
        "price": 110,
        "ankle": jewels.ANKLET,
        "words": "It makes a tiny noise when I walk. I used to sneak up on people. "
        "Now I arrive.",
    },
    "hoop": {
        "shop": "jewels",
        "name": "One gold earring",
        "price": 120,
        "ear": jewels.HOOP,
        "words": "Only one. Two is jewellery. One is a story, and I'm not telling it.",
    },
    "trunk ring": {
        "shop": "jewels",
        "name": "A trunk piercing",
        "price": 150,
        "trunk": jewels.TRUNK_RING,
        "words": "I didn't cry. My eyes did something, but I wasn't involved. Don't "
        "ask me to sneeze.",
    },
    "hearts": {
        "shop": "jewels",
        "name": "Heart sunglasses",
        "price": 160,
        "eyes": jewels.HEARTS,
        "words": "Everything looks pink, and everybody looks like they mean well. "
        "I'm keeping them on indoors.",
    },
    "flower crown": {
        "shop": "jewels",
        "name": "A crown of flowers",
        "price": 180,
        "hat": jewels.FLOWER_CROWN,
        "words": "They never wilt. I asked how. The tortoise said \"slowly\", and "
        "looked at the door.",
    },
    "pearl": {
        "shop": "jewels",
        "name": "A pearl earring",
        "price": 220,
        "ear": jewels.PEARL,
        "words": "An oyster had something annoying in its house for years, and made "
        "this out of it. I think about that a lot.",
    },
    "monocle": {
        "shop": "jewels",
        "name": "A gold monocle",
        "price": 260,
        "eyes": jewels.MONOCLE,
        "words": "There's nothing wrong with my eye. There's something wrong with "
        "how seriously people take me.",
    },
    "trunk diamond": {
        "shop": "jewels",
        "name": "A trunk diamond",
        "price": 400,
        "trunk": jewels.TRUNK_DIAMOND,
        "words": "When I point at things now, they feel chosen. I've pointed at a "
        "lot of things this morning.",
    },
    "diamond crown": {
        "shop": "jewels",
        "name": "The diamond crown",
        "price": 800,
        "hat": jewels.DIAMOND_CROWN,
        "words": "It was in the window with no price on it. I've walked past it every "
        "day. I never said anything. I'm saying it now.",
    },
}
# The bookshop has closed. The books that you gave him are still his, in his house.
for name, book in BOOKS.items():
    THINGS[name] = {**book, "shop": "books"}



def part_of(name):
    """Which part of him it's for, or None if he can't wear it."""
    return next((part for part in PARTS if part in THINGS[name]), None)


def looks_of(thing):
    """What to show on a page. If it's something to wear, show it on him."""
    worn = {part: thing[part] for part in PARTS if part in thing}
    return {"wearing": worn} if worn else {"picture": thing["picture"]}


def small_picture(thing):
    """Just the thing itself, or None for a scarf, which is only two colours."""
    if "picture" in thing:
        return thing["picture"]
    parts = [part for part in PARTS if part in thing and part != "scarf"]
    rows = thing[parts[0]] if parts else None
    return rows["side"] if isinstance(rows, dict) else rows


# What he says when he gets one, by the kind of shop it came from
THANKS = {
    "treats": "It's gone. I'd like to say I savoured it. I was there, and I didn't.",
    "plants": "I've put it by my front door. I said good morning to it. We'll see.",
    "clothes": "I'm wearing it now. I'm never taking it off. I might take it off.",
    "jewels": "Don't look at me. Look at me. Is it too much? It's too much. I love it.",
}

# One for every week, in this order. They're yours whatever kind of week it was.
GIFTS = [
    {
        "name": "A paper star",
        "picture": art.PAPER_STAR,
        "words": "I folded it myself. It took four goes. I sat on the third one.\n\n"
        "It's for starting. Nobody gives you anything for starting, and it's the "
        "hardest bit. Everything after it is only more.\n\n"
        "Put it somewhere you'll see it by accident.",
    },
    {
        "name": "A ticket for one free evening",
        "picture": art.TICKET,
        "words": "It says: \"The holder may do nothing useful from six o'clock until "
        "bed. No reasons needed. Not valid for feeling bad about it.\"\n\n"
        "I had it stamped at the desk. The man asked what it was for. I said it was "
        "for you. He stamped it twice.",
    },
    {
        "name": "A pebble, already warm",
        "picture": art.PEBBLE,
        "words": "I carried it in my trunk all week so that it wouldn't be cold when "
        "you got it. You can't tell from the picture, so I'm telling you.\n\n"
        "It's been a pebble for a very long time and it isn't in a hurry. I thought "
        "you could borrow some of that.",
    },
    {
        "name": "A red leaf",
        "picture": art.LEAF,
        "words": "It fell right in front of me, so I think it was delivered.\n\n"
        "A small poem comes with it. I wrote it on the way here:\n\n"
        "The tree let go of all it had\nand didn't call it losing.\n"
        "It stood there, looking rather glad.\nIt said that it was choosing.",
    },
    {
        "name": "Weather in a ball",
        "picture": art.SNOW_GLOBE,
        "words": "If it's been that sort of week, shake it, and then watch it settle. "
        "It always settles. I've checked it more times than I'd like to say.\n\n"
        "Nothing in there is broken. It's only been shaken. I'll leave that with you.",
    },
    {
        "name": "A bookmark",
        "picture": art.BOOKMARK,
        "words": "For the book you stopped reading. Not to make you finish it. It "
        "only holds the place, and it doesn't ask questions.\n\n"
        "Stopping isn't the same as quitting. One of them has a bookmark.",
    },
    {
        "name": "A key to nothing",
        "picture": art.KEY,
        "words": "I found it in the lost property at The Cloakroom. It doesn't fit "
        "any door in the street. I tried them all, and I met two neighbours.\n\n"
        "So it's for a door that isn't there yet. You'll know. Keep it in your "
        "pocket until then, and jingle it when you need to look important.",
    },
    {
        "name": "A postcard from next year",
        "picture": art.POSTCARD,
        "words": "The stamp has a date on it that hasn't happened. The writing looks "
        "like yours, but calmer. It says:\n\n"
        "\"It got lighter in the evenings. You kept going, even on the odd days. "
        "Thank the elephant.\"\n\n"
        "I didn't add that last part. I might have added it.",
    },
]

# When he has given you all of those, until we've written some more
POUCH = {
    "name": "A little bag of coins",
    "picture": art.COIN,
    "words": "I'm still wrapping the next proper one. It's an odd shape.\n\n"
    "So here are ten coins from my own savings. I was going to buy a trombone. "
    "The neighbours have asked me to thank you.",
}
POUCH_HOLDS = 10
