"""June's pictures: the evolution of light.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
smithsonianmag.com (first fire, lasers), archeologie.culture.gouv.fr/lascaux,
energy.gov, nobelprize.org
"""

from month_art import cut_out

ABOUT = "the evolution of light, from a campfire to a laser"

PICTURES = cut_out(
    """
......r.......
......rr......
.....rrr..r...
..r..rorr.r...
..rr.roor.rr..
..rorrooorrr..
.rroroyoorror.
.rooooyyoooor.
.royooyyyoyor.
.rooyyywyyyor.
..royywwyyor..
...rooyyoor...
.kkkkkrrkkkkk.
kntntkkkktntnk
knnnnkttknnnnk
.kkkkkkkkkkkk.

......r.......
.....ror......
.....oyo......
....royor.....
....oywyo.....
....oywyo.....
.kkkkoyokkkkk.
kaakkkkkkkkaak
kAaaaaaaaaaaAk
kAAaaaaaaaaAAk
.kAAAAAAAAAAk.
..kkkkkkkkkk..

....kkkkkk....
..kkyyyyyykk..
.kyywwyyyyyyk.
.kywwyyyyyyyk.
kywwyyyyyyyyyk
kywyykyykyyyyk
kyyykrkkrkyyyk
kyyyykyykyyyyk
.kyyykyykyyyk.
.kyyykyykyyyk.
..kyykyykyyk..
...kkkkkkkk...
....kaaaak....
....kAAAAk....
....kaaaak....
.....kkkk.....

.....kkkk.....
...kkbllbkk...
..kbllwwllbk..
..kblwwllbbk..
..kblwllllbk..
..kbllllllbk..
..kblkkkklbk..
..kblkaaklbk..
..kblkaaklbk..
..kbbkkkkbbk..
..kkkkkkkkkk..
....kA..kA....
....kA..kA....
....kA..kA....
....kA..kk....
....kk........

.............r
............rp
...........rpr
..........rpr.
.........rpr..
........rpr...
..kkkk.rpr....
.kaaaakpr.....
kaaaaaakk.....
kaAkkAaak.....
kaAkkAaak.....
kaaaaaak......
.kaaaak.......
.kkkkkkk......
kAAAAAAAk.....
kkkkkkkkk.....
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Fire",
        "like": "about a million years ago",
        "says": "It's warm. It's started. Don't put your scarf near it.",
        "is": "For most of history, this was the only light after dark. It cooked, "
        "too.",
        "facts": [
            "The oldest good proof of people using fire is in Wonderwerk Cave, in "
            "South Africa.",
            "They found ash and burnt bones there. They're about a million years old.",
            "That fire was hotter than 480 degrees Celsius, and it probably burned "
            "grass and leaves.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Stone lamp",
        "like": "in the Stone Age",
        "says": "You can carry it. Mind the ears.",
        "is": "A flat stone with a small hollow in it, to hold fat that burned "
        "slowly. Now light could move.",
        "facts": [
            "More than 100 lamps were found in the Lascaux cave, in France, where the "
            "famous paintings are.",
            "Most of them were simple bits of limestone, with a dip in the middle.",
            "A few were beautiful. One's carved from red sandstone.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Light bulb",
        "like": "1879",
        "says": "I've had an idea. It's about light bulbs.",
        "is": "Electricity heats a thin thread until it glows. No smoke, no flame, "
        "and no fat.",
        "facts": [
            "One of Edison's first good bulbs lasted 14 and a half hours.",
            "Then he tried a thread made of bamboo. Some of those lasted 1,200 hours.",
            "Old bulbs turn only about 10% of their energy into light. The rest is "
            "mostly heat.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "LED",
        "like": "1962",
        "says": "It's tiny, and it's never been tired in its life.",
        "is": "A chip that glows when electricity goes through it. It wastes far less "
        "on heat than a bulb.",
        "facts": [
            "The first ones that you could see were red. Blue was so hard that it won "
            "a Nobel Prize.",
            "An LED can last for up to 100,000 hours. An old bulb lasts about 1,000.",
            "You need red, green and blue to make white. That's why everybody wanted "
            "the blue one.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Laser",
        "like": "1960",
        "says": "It's light that knows exactly where it's going. Imagine.",
        "is": "Light in one colour, all marching in step, in a very thin line.",
        "facts": [
            "At first, nobody knew what it was for. They called it \"a solution "
            "looking for a problem\".",
            "Astronauts left mirrors on the Moon, and people on Earth bounce lasers "
            "off them.",
            "Lasers read bar codes, cut steel, and do eye operations.",
        ],
    },
]

HONEST = (
    "I've cheated once. The first laser was built in 1960, and the red LED came two "
    "years later. I put the laser last because it looks better there.\n\n"
    "A laser isn't a better lamp, either. You can't read in bed with one, and you "
    "should never look into one.\n\n"
    "And Edison didn't invent the light bulb on his own. Joseph Swan made one in "
    "England, and other people were close."
)
