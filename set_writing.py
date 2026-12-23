"""May's pictures: the evolution of writing.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
sites.utexas.edu/dsb, guinnessworldrecords.com, metmuseum.org (papyrus),
bookriot.com, blog.oup.com, home.cern
"""

from month_art import cut_out

ABOUT = "the evolution of writing, from a lump of clay to a web page"

PICTURES = cut_out(
    """
..kkkkkkkkkk..
.kttttttttttk.
kttnttntttnttk
kttnnttnttnntk
kttntttnttnttk
kttttttttttttk
ktnttnttnnttsk
ktnnttnttnttsk
ktnttnttnntssk
kttttttttttssk
kttntnnttntssk
.ktnttnttnssk.
..kkkkkkkkkk..

kkkkkkkkkkkkkk
knssssssssssnk
knssssssssssnk
kkkkkkkkkkkkkk
..ksskssskssk.
..kssssssssssk
..kskkskkskssk
..ksssssssssk.
..kskskkkskssk
..ksssssssssk.
..kskkskskkssk
kkkkkkkkkkkkkk
knssssssssssnk
knssssssssssnk
kkkkkkkkkkkkkk

.kkkkkkkkkkkk.
.knnnnnnnnnnk.
.kkkkkaakkkkk.
..kn..kk..nk..
..kn..aa..nk..
.kkkkkaakkkkk.
.kaaaaaaaaaakk
.kkkkkkkkkkkk.
..kwwwwwwwwk..
..kwkwkkwkwk..
.kkkkkkkkkkkk.
.kttttttttttk.
.kkkkkkkkkkkk.
..kn......nk..
..kn......nk..
.kkkk....kkkk.

...kkkkkkkk...
...kwwwwwwk...
...kwkkwkwk...
...kwwwwwwk...
...kwkwkkwk...
kkkkkkkkkkkkkk
kakAAAAAAAAkak
kkkkkkkkkkkkkk
..kggggggggk..
.kgwgwgwgwggk.
.kggwgwgwgwgk.
kggwgwgwgwgwgk
kgggwwwwwwgggk
kGGGGGGGGGGGGk
kkkkkkkkkkkkkk

kkkkkkkkkkkkkk
krkykgkaaaaaak
kkkkkkkkkkkkkk
kwwwwwwwwwwwwk
kwbbbbbbwllllk
kwwwwwwwwllglk
kwkkkkkkwlgggk
kwwwwwwwwggggk
kwkkkwbbwwwwwk
kwwwwwwwwwwwwk
kwkkkkkkkkwwwk
kwwwwwwwwwwwwk
kwbbbwkkkkkkwk
kwwwwwwwwwwwwk
kkkkkkkkkkkkkk
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Clay tablet",
        "like": "about 3200 BC",
        "says": "It's a receipt. All of history starts with a receipt.",
        "is": "The first writing we know of: marks pressed into wet clay, in what's "
        "now Iraq.",
        "facts": [
            "For hundreds of years, writing was only used for keeping accounts.",
            "Before writing, people counted their goods with little clay shapes.",
            "People went on writing on clay for more than 3,000 years.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Papyrus scroll",
        "like": "ancient Egypt",
        "says": "It rolls up. You can't roll up a brick. I've tried.",
        "is": "Strips of a tall water plant, pressed flat and dried. It was light, so "
        "words could travel.",
        "facts": [
            "The oldest one with writing on it is a work diary. A man called Merer "
            "moved stone for a pyramid.",
            "One of the longest is about 41 metres. That's longer than three buses.",
            "The same plant was used for boats, baskets, ropes and sandals.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Printing press",
        "like": "like Gutenberg's, 1455",
        "says": "It does the same page twice! On purpose!",
        "is": "Little metal letters, ink, and a big squeeze. Before this, books were "
        "copied by hand.",
        "facts": [
            "Gutenberg printed about 180 Bibles. 49 of them are still here.",
            "Each page needed about 2,500 little pieces of metal type.",
            "One of his Bibles cost a clerk about three years' wages.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Typewriter",
        "like": "1874",
        "says": "It goes ping. I'd write a whole novel for that ping.",
        "is": "Now one person at a desk could print. It was first sold by a company "
        "that made guns.",
        "facts": [
            "The first ones only had capital letters. EVERYBODY SOUNDED LIKE THIS.",
            "The letters on your keyboard are still in the order that was chosen for "
            "typewriters.",
            "Mark Twain was the first author to send in a typed book.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Web page",
        "like": "1990",
        "says": "Anybody can read it, anywhere. I've put up a page about toast.",
        "is": "Words that can be in every country at once, with links that jump from "
        "one page to another.",
        "facts": [
            "The first website ran on one computer in Switzerland. It had a note on "
            "it: \"DO NOT POWER IT DOWN!!\"",
            "In 1993 the web was given away for free, to everybody.",
            "At the end of 1994 there were 10,000 web servers, and 10 million people "
            "using them.",
        ],
    },
]

HONEST = (
    "These are in the right order in time, but none of them replaced the one before. "
    "You still write on paper. You've probably got a receipt on you.\n\n"
    "Writing wasn't invented only once, either. People worked it out in more than one "
    "place, without telling each other.\n\n"
    "And Europe wasn't first with printing. China and Korea had been doing it for "
    "hundreds of years before Gutenberg."
)
