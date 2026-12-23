"""September's pictures: the evolution of looking up.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
popsci.com (telescopes), pwg.gsfc.nasa.gov, history.aip.org, science.nasa.gov
(Hubble, Webb)
"""

from month_art import cut_out

ABOUT = "the evolution of looking up, from a wooden tube to a gold mirror in space"

PICTURES = cut_out(
    """
...........kk.
.........kkyyk
.......kkttyyk
.....kknttttk.
...kkyynttkk..
..knnyynkk....
.knnnnkk......
knnkkkn.......
kkkkn.kn......
...nk..nk.....
..nk.k..nk....
..nk.nk.nk....
.nk..nk..nk...
.nk..nk..nk...
nk...nk...nk..

.......kkkkkk.
......kwwwwwk.
......ktttttk.
......kwwwwwk.
......kwwwwwkk
......kwwwwwak
......kwwwwwkk
......kwwwwwk.
......kttttk..
......kwwwwk..
.....kkkkkkkk.
......kyyyyk..
...kkkkyyyykkk
..kttttttttttk
..kkkkkkkkkkkk

..y....kk....y
......kaak....
....kkakkakk..
...kaaakkaaak.
..kaaaakkaaaak
..kaaaakkaaaak
.kaaaaakkaaaak
.kwwwwwwwwwwwk
.kwwwwwwwwwwwk
.kwwwwkkkwwwwk
.kwwwwknkwwwwk
kkkkkkkkkkkkkk
.gGgggGgggGgg.
ggggGgggggGggg
GgggggGgggggGg

.........kkkk.
........kaaaak
.kkk...kaaaaak
kyyyk.kaaaaaak
kyoyykaaaaaak.
kyyoykaaaaak..
.kyykaaaaak...
..kaaaaaakkk..
...kaaaakyyyk.
..kaaaakyyoyyk
.kwaaakkyoyyyk
kwwaak..kyyyk.
kkwwk....kkk..
kkkk..........

....kkkkkk....
..kkyykkyykk..
.kyykyyyykyyk.
.kyykyyyykyyk.
kykkyykkyykkyk
kyyyykyykyyyyk
kyyyykyykyyyyk
kykkyykkyykkyk
.kyykyyyykyyk.
.kyykyyyykyyk.
..kkyykkyykk..
kkkkkkkkkkkkkk
.pppppppppppp.
kkkkkkkkkkkkkk
.vvvvvvvvvvvv.
..kkkkkkkkkk..
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Galileo's telescope",
        "like": "1609",
        "says": "It's a tube. I've seen the inside of my own hat, mostly.",
        "is": "Two bits of glass in a tube. He pointed it at the sky, and everything "
        "got less tidy.",
        "facts": [
            "He found moons going round Jupiter. So not everything goes round the "
            "Earth.",
            "His first one made things look 3 times closer. His best managed about 30.",
            "He didn't invent it. People who made glasses in the Netherlands got "
            "there first.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Mirror telescope",
        "like": "like Newton's, 1668",
        "says": "It's got a mirror. I look very well in it.",
        "is": "Isaac Newton used a curved mirror instead of a lens. Nearly every big "
        "telescope does it now.",
        "facts": [
            "His mirror was less than 4 centimetres wide.",
            "It still made things look about 40 times closer.",
            "In 1781 William Herschel found a whole new planet with a mirror "
            "telescope. It was Uranus.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Mountain telescope",
        "like": "like the Hooker, 1917",
        "says": "We've gone up a mountain. I'd like it noted that I walked.",
        "is": "The air makes stars blurry. On top of a mountain there's less of it in "
        "the way.",
        "facts": [
            "The Hooker telescope has a mirror that's 2.5 metres wide.",
            "It was the biggest in the world when it was built, in 1917.",
            "Edwin Hubble used it in the 1920s. The next telescope is named after him.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Hubble",
        "like": "1990",
        "says": "It needed glasses at first. I've never liked it more.",
        "is": "A telescope that goes round the Earth, above nearly all of the air.",
        "facts": [
            "Its first photos were blurry. The mirror was wrong, by less than the "
            "width of a hair.",
            "In December 1993, astronauts flew up and fixed it.",
            "Its mirror is 2.4 metres wide.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Webb",
        "like": "2021",
        "says": "It's a gold flower, and it can see nearly to the beginning.",
        "is": "The most powerful telescope in space. It sees a kind of light that we "
        "can't, so it can look through dust.",
        "facts": [
            "Its mirror is made of 18 pieces, and all the gold on it weighs about as "
            "much as a golf ball.",
            "It's 1.5 million kilometres away. That's about four times as far as the "
            "Moon.",
            "It left on Christmas Day, in 2021.",
        ],
    },
]

HONEST = (
    "These are in the right order in time, but Webb didn't replace Hubble. They see "
    "different kinds of light, and they work together.\n\n"
    "Mountains haven't finished, either. The biggest mirrors of all are still down "
    "here, because it's easier to build a big thing when you don't have to post it.\n\n"
    "When you look far away, you look back in time. Webb sees light that set off more "
    "than 13 billion years ago."
)
