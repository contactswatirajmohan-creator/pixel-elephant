"""March's pictures: the evolution of flying.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
en.chateauversailles.fr, history.com, nasa.gov (Kitty Hawk, space station), space.com
(Saturn V), weforum.org (747)
"""

from month_art import cut_out

ABOUT = "the evolution of flying, from a hot-air balloon to a space station"

PICTURES = cut_out(
    """
....kkkkkk....
..kkryrryrkk..
.kryrryyrryrk.
.kryrryyrryrk.
kyryrryyrryryk
kyryrryyrryryk
kbbbbbbbbbbbbk
.kryrryyrryrk.
.kyryrryyryrk.
..kryryyryrk..
...kkkkkkkk...
....k.oo.k....
....kkookk....
....kttttk....
....kttttk....
....kkkkkk....

.kkkkkkkkkkkk.
kwwwwwwwwwwwwk
.kkkkkkkkkkkk.
..n.n.kk.n.n..
kkn.n.kkkn.nkk
kk.nn.ttk.nnkk
..n.n.ttkn.n..
..n.nkkkkn.n..
.kkkkkkkkkkkk.
kwwwwwwwwwwwwk
.kkkkkkkkkkkk.
...n......n...
.kttttttttttk.
..kkkkkkkkkk..

kk............
kbk........kk.
kbbk.....kkwwk
kbbbkkkkkwwdwk
kwwwwwwwwwwwwk
.kwbwbwbwbwwk.
..kwwwkaakwwk.
...kkkaakkkk..
....kaakkrk...
...kaak.kkk...
..kaak........
..kkk.........

......kk......
......kk......
.....kwwk.....
.....kwwk.....
....kwwwwk....
....kwkkwk....
....kwwwwk....
....kwrrwk....
....kwwwwk....
....kkkkkk....
....kwkkwk....
....kwwkwk....
...kkwwwwkk...
..krkkkkkkrk..
....yooooy....
.....yooy.....

kkkk......kkkk
kdbk......kbdk
kbdk..kk..kdbk
kdbk.kwwk.kbdk
kbdk.kaak.kdbk
kkkkkkaakkkkkk
.AAAAAwwAAAAA.
kkkkkkaakkkkkk
kbdk.kaak.kdbk
kdbk.kwwk.kbdk
kbdk.kaak.kdbk
kdbk..kk..kbdk
kkkk......kkkk
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Hot-air balloon",
        "like": "1783",
        "says": "It goes up. We'll talk about steering later.",
        "is": "Hot air is lighter than cold air. Put enough of it in a bag, and the "
        "bag leaves.",
        "facts": [
            "The first passengers were a sheep, a duck and a cockerel. They flew for "
            "eight minutes.",
            "All three landed safely, and the king gave them a home at Versailles.",
            "Two months later, two people flew over Paris for about half an hour.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "The first aeroplane",
        "like": "like the Wright Flyer, 1903",
        "says": "It hopped. I'm counting it as flying.",
        "is": "An engine, two wings, and two brothers who fixed bicycles and wouldn't "
        "let it go.",
        "facts": [
            "Its first flight lasted 12 seconds. It went 120 feet, which is about 37 "
            "metres.",
            "They flew four times that day. The longest was 59 seconds.",
            "A bit of its wing went to the Moon in 1969, with Neil Armstrong.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Jumbo jet",
        "like": "like the 747, 1969",
        "says": "Four hundred people in the sky, and somebody's got egg sandwiches.",
        "is": "Jet engines made flying fast, and big planes made it cheap enough for "
        "a lot more people.",
        "facts": [
            "The 747 could carry about 400 people.",
            "It was the biggest passenger plane in the world until 2007.",
            "The building that they're made in is so big that 75 football fields "
            "would fit in it.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Moon rocket",
        "like": "like Saturn V, 1969",
        "says": "Please keep your trunk inside at all times.",
        "is": "A rocket carries everything it needs with it, so it can fly where "
        "there's no air at all.",
        "facts": [
            "Saturn V was 111 metres tall, and it carried people to the Moon.",
            "Full of fuel, it weighed about 2.8 million kilos.",
            "The last one took off in 1973. It carried Skylab, a space station.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Space station",
        "like": "",
        "says": "We live up here now. I've brought a cushion.",
        "is": "A home and a lab in space, run by 15 countries together. It's as long "
        "as a football field.",
        "facts": [
            "It goes round the Earth about every 90 minutes. That's 16 times a day.",
            "Somebody has been living on it every single day since November 2000.",
            "The people on it exercise for two hours a day, so that their muscles "
            "don't shrink.",
        ],
    },
]

HONEST = (
    "These are in the right order in time, but each one works in its own way.\n\n"
    "A balloon floats. A plane needs air under its wings. A rocket pushes itself "
    "along, and doesn't need air at all.\n\n"
    "And the space station isn't really flying. It's falling, all the time, but it's "
    "going sideways so fast that it keeps missing the Earth. I find that very "
    "encouraging."
)
