"""November's pictures: the evolution of telling the time.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
nist.gov (a walk through time, second past, taking measure), wikipedia.org (Astron)
"""

from month_art import cut_out

ABOUT = "the evolution of telling the time, from a shadow to an atom"

PICTURES = cut_out(
    """
......k.......
.....kyk......
.....kyyk.....
.....kyyyk....
..kkkkyyyykk..
.kaakkyyyyaak.
kaakaakyyykaak
kakaaaaAAAAkak
kaakaaaaAAkaak
.kaakkkkkkaak.
kkkkkkkkkkkkkk
kAAAAAAAAAAAAk
kkkkkkkkkkkkkk

.kkkkkkkk.....
.ktttttttk....
.ktbbbbbtk....
.ktbbbbbtkk...
..ktttttkkb...
..kkkkkkk.b...
..........b...
.....kkkkkbkkk
.....ktttktttk
.....kt..b..tk
.....kt.kb..tk
.....ktlbblbtk
.....ktbbbbbtk
.....ktbbbbbtk
.....ktttttttk
.....kkkkkkkkk

.....kkkk.....
...kknnnnkk...
..knnnnnnnnk..
..knkwwwwknk..
..knwwkwwwnk..
..knwwkkkwnk..
..knwwwwwwnk..
..knkwwwwknk..
..knnnnnnnnk..
..knkkkkkknk..
..knkkykkknk..
..knkkykkknk..
..knkyyykknk..
..knkyyykknk..
.knnnnnnnnnnk.
.kkkkkkkkkkkk.

....kddddk....
....kdddkk....
....kddddk....
...kkkkkkkk...
..kaaaaaaaak..
.kakkkkkkkkak.
.kakggkgkgkaky
.kakgkkgkgkaky
.kakggkgggkak.
.kakkgkkkgkak.
.kakggkkkgkak.
..kkkkkkkkkk..
...kaaaaaak...
....kddddk....
....kkdddk....
....kddddk....

.....bbbb.....
...bb....bb...
..b........b..
.b...kkkk...b.
rbb.krrook.bbb
b..bkroyokb..b
b...broyob...b
b..bkooookb..b
bb.bkroorkb.bb
.bb..kkkk..bb.
.b.b......b.b.
.b..bbbbbb..b.
..b........y..
...bb....bb...
.....bbbb.....
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Sundial",
        "like": "about 1500 BC",
        "says": "It's stopped. Oh. It's night.",
        "is": "A stick, a shadow and some lines. The shadow moves as the day goes by.",
        "facts": [
            "In Egypt they had one that you could carry around, 3,500 years ago.",
            "Even earlier, people watched the shadows of tall stone towers. They knew "
            "when it was noon.",
            "By 30 BC, somebody had listed 13 different kinds.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Water clock",
        "like": "about 1500 BC",
        "says": "It drips. I've started needing the loo at regular times.",
        "is": "Water drips out of a pot at a steady speed. Now you could tell the "
        "time in the dark.",
        "facts": [
            "The Greeks called it a \"water thief\".",
            "One was found in the tomb of a pharaoh, Amenhotep I.",
            "There's a tower in Athens that once had a 24-hour water clock inside it.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Pendulum clock",
        "like": "1656",
        "says": "Tick. I'm waiting for the other one. Tock. There it is.",
        "is": "A weight on a rod swings, and each swing takes the same time. That was "
        "the trick.",
        "facts": [
            "Clocks before this could be wrong by 15 minutes a day.",
            "The first pendulum clock was wrong by less than one minute a day.",
            "It was invented by Christiaan Huygens, in the Netherlands.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Quartz watch",
        "like": "1969",
        "says": "It's got a crystal in it. It's very calm about everything.",
        "is": "Electricity makes a tiny crystal shake, thousands of times a second. "
        "The watch counts.",
        "facts": [
            "The first one went on sale in Tokyo, on Christmas Day in 1969.",
            "It cost about as much as a car.",
            "It was only wrong by about a minute a year.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Atomic clock",
        "like": "",
        "says": "It's never late. I don't know how it makes friends.",
        "is": "Atoms all tick at exactly the same speed, everywhere. So we count them.",
        "facts": [
            "A second is officially 9,192,631,770 ticks of a caesium atom.",
            "The best new ones would be wrong by one second in 15 billion years.",
            "Your phone's map needs them. Without the right sums, it would be 10 "
            "kilometres out in a day.",
        ],
    },
]

HONEST = (
    "These are in order, more or less. Sundials and water clocks are both so old that "
    "nobody knows which came first.\n\n"
    "And time isn't the same everywhere. A clock on a high shelf runs a tiny bit "
    "faster than one on the floor. The best atomic clocks can notice a difference of "
    "one millimetre.\n\n"
    "So if you're late, you could say that you live on a low floor."
)
