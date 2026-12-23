"""December's pictures: the life of one huge star.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
science.nasa.gov/universe/stars, imagine.gsfc.nasa.gov (stars), space.com/blue-stars
"""

from month_art import cut_out

ABOUT = "the life of one huge star, from a cloud of gas to a black hole"

PICTURES = cut_out(
    """
..............
.....vvv......
...vvpppvv.vv.
..vpppwpppvppv
.vppwpppppppv.
vVpppppVpppwpv
vVVppVVVVppppv
.vVVVVpppVVpv.
..vVpppwppVVv.
.vpppppppppVVv
vppwpppVVpppVv
.vppppVVVVppv.
..vvpvv.vvvv..

......bb......
......bb......
.....lb.......
......lb......
....kkkkkk....
...krrooork...
.kkroyyyyorkk.
ntkroywwyorktn
tstkoywwyoktst
ntkroywwyorktn
.kkroyyyyorkk.
...krrooork...
....kkkkkk....
......bl......
.......bl.....
......bb......

......ll......
......bl......
.b....ll....b.
..l.kkkkkk.l..
...kbllllbk...
..kblwwwwlbk..
..klwwwwwwlk..
llklwwwwwwlkll
bbklwwwwwwlkbb
..klwwwwwwlk..
..kblwwwwlbk..
...kbllllbk...
..l.kkkkkk.l..
.b....ll....b.
......lb......
......ll......

....eeeeee....
..eerrrrrree..
.errrrorrrrre.
.erroorrrooore
errrooooorrrre
errrrooyoorrre
erorroyyyoorre
erooroyyyyorre
errrooyyyoorre
errrrooooorrre
erroorroorrrre
errrorrrrrorre
.errrrrrooorre
.erroorrrrrre.
..eerrrrrree..
....eeeeee....

.....eooe.....
...eoyyyyoe...
..eoykkkkyoe..
.eoykkkkkkyoe.
.oykkkkkkkkyo.
eoykkkkkkkkyoe
oykkkkkkkkkkyo
oykkkkkkkkkkyo
yyyyyyyyyyyyyy
wwwwwwwwwwwwww
yyyyyyyyyyyyyy
eoykkkkkkkkyoe
.eoykkkkkkyoe.
..eoykkkkyoe..
...eoyyyyoe...
.....eooe.....
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Molecular cloud",
        "like": "",
        "says": "It's only fog. But it's got plans.",
        "is": "A huge, cold cloud of gas and dust, out in space. Every star starts "
        "inside one.",
        "facts": [
            "The biggest ones hold 10 million times as much stuff as our Sun.",
            "They can be hundreds of light years wide. Light needs hundreds of years "
            "to cross one.",
            "They have to be cold. The cold lets the gas clump together, and a clump "
            "can become a star.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Protostar",
        "like": "a baby star",
        "says": "It's started glowing. I haven't said anything, in case it stops.",
        "is": "A clump of the cloud has fallen in on itself, and its middle is "
        "getting hot. It isn't a star yet.",
        "facts": [
            "Its middle has to reach 15 million degrees before it can burn like a "
            "star.",
            "At first its heat doesn't come from burning. It comes from falling in on "
            "itself.",
            "The Webb telescope has photographed young stars that are only a few "
            "hundred thousand years old.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Blue star",
        "like": "",
        "says": "It's hotter than it looks, and it looks hot.",
        "is": "A star much heavier than our Sun, burning at full power. It's blue "
        "because it's so hot.",
        "facts": [
            "The biggest stars burn out first. Some only last a few million years.",
            "Our Sun is smaller and slower, so it should burn for about 10 billion "
            "years.",
            "The heaviest star we've measured has at least 265 times as much in it as "
            "our Sun.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Red supergiant",
        "like": "like Betelgeuse",
        "says": "It's enormous, and it's a bit wobbly. I relate to it.",
        "is": "The same star when it's old. It's running out of fuel, so it swells up "
        "and turns red.",
        "facts": [
            "Betelgeuse is about 700 times wider than our Sun.",
            "Betelgeuse is about 700 light years away. The light you see tonight left "
            "it about 700 years ago.",
            "Betelgeuse will explode one day. Probably in about 100,000 years, so "
            "there's time for tea.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Black hole",
        "like": "",
        "says": "It pulls everything in. My hat's gone.",
        "is": "The star explodes, and its middle falls in on itself. Not even light "
        "can get back out.",
        "facts": [
            "The bright ring is real. It's gas and dust, glowing as it goes round.",
            "Black holes don't suck things in like a vacuum cleaner. That's a myth.",
            "The nearest one we know of is Gaia BH1, about 1,500 light years away. "
            "That's a good distance.",
        ],
    },
]

HONEST = (
    "This one's a true story, in the right order. One star really does all of this.\n\n"
    "But only a huge one. It takes about 20 times as much as our Sun to end up as a "
    "black hole. A slightly smaller star leaves a tiny, heavy ball instead, called a "
    "neutron star.\n\n"
    "Our Sun is far too small for either. In about 5 billion years it swells into a "
    "red giant, and it ends as a white dwarf, which is a small, hot ember."
)
