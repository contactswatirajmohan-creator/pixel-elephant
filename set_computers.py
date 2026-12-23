"""January's pictures: the evolution of computers.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
computerhistory.org, theconversation.com (phones and Apollo), engadget.com (quantum)
"""

from month_art import cut_out

ABOUT = "the evolution of computers, from an abacus to a quantum computer"

PICTURES = cut_out(
    """
kkkkkkkkkkkkkk
knnnnnnnnnnnnk
kn.r..r..r..nk
kn.r..n..r..nk
kn.n..r..n..nk
knnnnnnnnnnnnk
kn.y..n..y..nk
kn.y..y..n..nk
kn.y..y..y..nk
kn.n..y..y..nk
kn.y..y..y..nk
knnnnnnnnnnnnk
kkkkkkkkkkkkkk

kkkkkkkkkkkkkk
kAAAAkAAAAkAAk
kAyAykAyyAkyAk
kAAAAkAAAAkAAk
kAyyAkyAyAkAyk
kAAAAkAAAAkAAk
kaaaakaaaakaak
karraknnnnkark
karraknyynkark
kaaaaknnnnkaak
kAbAAkAAAAkAAk
kAAbAkAbbAkAbk
kAbAAkAAAAkAAk
kkkkkkkkkkkkkk
.k..k....k..k.

..kkkkkkkkkk..
.kssssssssssk.
.kskkkkkkkksk.
.kskgkkkkkksk.
.kskggkgkkksk.
.kskgkkkkkksk.
.kskggggkkksk.
.kskkkkkkkksk.
.ksssssssrssk.
..kkkkkkkkkk..
.kttttttttttk.
kswswswswswssk
kwswswswswswsk
ksswwwwwwwsssk
kkkkkkkkkkkkkk

...kkkkkkkk...
..kkkkAAkkkk..
..kllllllllk..
..klrlylglbk..
..kllllllllk..
..klvlolplrk..
..kllllllllk..
..kbbbbbbbbk..
..kbgbybrbbk..
..kbbbbbbbbk..
..kddddddddk..
..kdwdwdwddk..
..kddddddddk..
..kkkkkkkkkk..
..kkkkwwkkkk..
...kkkkkkkk...

kkkkkkkkkkkkkk
yyyyyyyyyyyyyy
.o.t.o..o.t.o.
.o.t.o..o.t.o.
.yyyyyyyyyyyy.
..o.t.oo.t.o..
..o.t.oo.t.o..
..yyyyyyyyyy..
...o.toot.o...
...yyyyyyyy...
....o.oo.o....
....yyyyyy....
.....kkkk.....
.....kllk.....
.....kkkk.....
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Abacus",
        "like": "",
        "says": "It's never once needed charging.",
        "is": "Beads on rods. You slide them to add and take away. It's thousands of "
        "years old as an idea.",
        "facts": [
            "In 1946 in Tokyo, an abacus raced an electric calculator. The abacus "
            "won, 4 to 1.",
            "The Salamis tablet, from Greece, is the oldest counting machine that's "
            "survived.",
            "On a Japanese one, each rod has one bead above the bar and four below it.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Room-sized computer",
        "like": "like ENIAC, 1946",
        "says": "It needed the whole room. It didn't ask.",
        "is": "The first electronic computers were as big as a flat, and full of "
        "glass tubes.",
        "facts": [
            "ENIAC had about 18,000 glass tubes in it, and it weighed 30 tons.",
            "ENIAC was over 1,000 times faster than any computer before it.",
            "ENIAC filled more than 1,000 square feet. That's a decent flat in most "
            "cities.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Home computer",
        "like": "like the Apple II, 1977",
        "says": "It fits on a table now. It's bossy about the table.",
        "is": "Small and cheap enough for one person. This is when computers came "
        "home.",
        "facts": [
            "The Altair 8800, in 1975, cost $297. The case was extra.",
            "The Apple II came with a game, Breakout, on a cassette tape.",
            "One of its rivals, the TRS-80, sold 10,000 in its first month.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Smartphone",
        "like": "",
        "says": "It's in your pocket, and it knows about the biscuits.",
        "is": "A whole computer in your hand, with a camera, a map and most of your "
        "friends in it.",
        "facts": [
            "A phone has over a million times more working memory than the computer "
            "that flew to the Moon.",
            "It's over 100,000 times faster than that Moon computer, too.",
            "The computer that steered Apollo 11 to the Moon weighed 70 pounds. "
            "That's about 32 kilos.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Quantum computer",
        "like": "",
        "says": "It's yes and no at once. So am I, before breakfast.",
        "is": "Normal computers use bits: 0 or 1. This one uses qubits, which can be "
        "a mixture of both.",
        "facts": [
            "IBM's new ones are kept more than 180 times colder than deep space.",
            "The golden chandelier is really a fridge. Each layer is colder, and the "
            "chip's at the bottom.",
            "One day they could help to find new medicines, by copying how tiny "
            "molecules behave.",
        ],
    },
]

HONEST = (
    "These are in the right order in time. But I've skipped a lot, or we'd be here "
    "until March.\n\n"
    "A quantum computer isn't a better phone. It's a strange machine for a few very "
    "hard problems, and it still makes mistakes. You won't be keeping one in your "
    "coat.\n\n"
    "And people still use the abacus. Nobody told it to stop."
)
