"""July's pictures: the evolution of sending a message.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
loc.gov (Morse), npr.org, lindahall.org (Bell), mentalfloss.com (Marconi),
theiet.org, wikipedia.org (telecommunication), aarp.org
"""

from month_art import cut_out

ABOUT = (
    "the evolution of sending a message, from dots and dashes to a phone in your "
    "pocket"
)

PICTURES = cut_out(
    """
.....kkkk.....
....krrrrk....
.....kkkk..kk.
......kk..kyyk
.kkkkkkkkkkyyk
kyyyyyyyyyyyyk
.kkkkkkkkkkkk.
...kyk...kyk..
...kyk...kyk..
.kkkkkkkkkkkk.
kttttttttttttk
knnnnnnnnnnnnk
kkkkkkkkkkkkkk

..kkkkkkkkkk..
.kAAAAAAAAAAk.
kAAkkkkkkkkAAk
kAAk.kkkk.kAAk
kkkkkkAAkkkkkk
....kAAAAk....
...kkkkkkkk...
..kAAwwwwAAk..
..kAwwkkwwAk..
.kAAwkyykwAAk.
.kAAwkyykwAAk.
.kAAwwkkwwAAk.
kAAAAwwwwAAAAk
kAAAAAAAAAAAAk
kkkkkkkkkkkkkk

....kkkkkk....
..kkttttttkk..
.kttttttttttk.
.kttnnnnnnttk.
kttnnynnynnttk
kttnynnynnnttk
kttnnynnynnttk
kttnynnynnnttk
kttnnnnnnnnttk
kttttttttttttk
ktkkkkkkkkkktk
ktkwwwrwwwwktk
ktkkkkkkkkkktk
kttkykttttkykk
kttkkkttttkkkk
kkkkkkkkkkkkkk

............y.
.kk........y..
kbdk.....kk...
kdbdk...kaak..
.kbdbkkkaaaak.
..kdbkaakaak..
...kkaaaakk...
...kaawwaak...
...kaawwaakk..
...kkaaaakbdk.
.kaaakaakdbdk.
kaaaak.kkbdbdk
.kaak...kbdbk.
..kk.....kdk..
.y........k...
y.............

.........kk...
.........kk...
.........kk...
...kkkkkkkk...
...kwwwwwwk...
...kwkkkkwk...
...kwkggkwk...
...kwkkkkwk...
...kwwwwwwk...
...kwkwkwkk...
...kwwwwwwk...
...kwkwkwkk...
...kwwwwwwk...
...kwkwkwkk...
...kwwwwwwk...
...kkkkkkkk...
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Telegraph",
        "like": "1844",
        "says": "Dot. That's all I've got so far. Dot.",
        "is": "Taps sent down a wire as long and short clicks. Before this, most news "
        "only went as fast as a person could.",
        "facts": [
            "The first message on Morse's line was \"What hath God wrought\". A "
            "friend's daughter chose it.",
            "By 1851, America had more than 20,000 miles of telegraph wire.",
            "Samuel Morse was a painter before he was an inventor.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Telephone",
        "like": "1876",
        "says": "It rang! Quick, everybody look natural.",
        "is": "Now the wire could carry a voice. The first call went to the next room.",
        "facts": [
            "Alexander Graham Bell wanted people to answer with \"Ahoy!\". Edison "
            "preferred \"Hello\".",
            "Another inventor, Elisha Gray, sent in his papers on the same day. Bell "
            "beat him by hours.",
            "The first call was made on 10 March 1876, to Bell's helper, Mr Watson.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Radio",
        "like": "1901",
        "says": "No wires. I looked behind it. No wires!",
        "is": "Messages that go through the air, to anybody who's listening. Even to "
        "ships.",
        "facts": [
            "The first signal across the Atlantic was one letter: S. In Morse code, "
            "that's three dots.",
            "The Titanic called for help by radio, and more than 700 people were "
            "saved.",
            "Marconi was offered a free trip on the Titanic. He took a different ship.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Satellite",
        "like": "1962",
        "says": "It went to space and back, to say good morning.",
        "is": "Television signals can't bend round the Earth. So we put something up "
        "high, to pass them on.",
        "facts": [
            "Telstar, in 1962, sent live television between America and Europe.",
            "An earlier one, Echo, was only there to bounce signals off.",
            "Arthur C. Clarke wrote about the idea in 1945, before anything had been "
            "to orbit.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Mobile phone",
        "like": "1973",
        "says": "You can talk to anybody, anywhere. So naturally, nobody picks up.",
        "is": "A radio and a telephone in one, and you can walk about with it.",
        "facts": [
            "The first call in the street was to a rival, to tell him about it.",
            "That phone weighed more than a kilo.",
            "You could talk for 35 minutes. Then it needed 10 hours to charge.",
        ],
    },
]

HONEST = (
    "These are in the right order in time, but the first one here isn't the first "
    "ever. People had been sending news with drums, smoke and fires on hills for "
    "thousands of years.\n\n"
    "And the clever part is that nothing got thrown away. A mobile phone is a radio. "
    "Most messages between countries still go through cables under the sea, like the "
    "telegraph's did."
)
