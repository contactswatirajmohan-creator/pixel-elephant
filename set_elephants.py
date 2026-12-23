"""February's pictures: the evolution of elephants.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
smithsonianmag.com (ten ancient elephants), discoverwildlife.com, worldwildlife.org,
wikipedia.org (gomphothere)
"""

from month_art import cut_out

ABOUT = "the evolution of elephants, from something the size of a cushion to me"

PICTURES = cut_out(
    """
..........kk..
.........ktnk.
..kkkkkkkttttk
.kttttttttkttk
ktttttttttttnk
ktnttttttttkk.
ktnnttttnnk...
.kkttkkttk....
..kkk..kkk....

..........kk..
..kkkkkkkkAAk.
.kAAAAAAAAkAAk
kAAAAAAAAAAAAk
kAAAAAAAAAAAAk
kAAAAAAAAAAwkk
kAAAAAAAAAkw..
.kAAkkkAAk....
.kaakbbkaakbb.
bbkkbbbbkkbbbb
bbbbbbbbbbbbbb
dbbbdbbbdbbbdb

.......kkkk...
..kkkkkttttk..
.ktttktttkttk.
kttttktttttttk
kttttttttttttk
ntttttttktwwtk
ktttttttktkwwk
knttttttkttkww
knttttkkkkttk.
knnnnttkwwkttk
kttkkttkkwwktk
kttk.kttk.kwwk
knnk.knnk..kk.
kkkk.kkkk.....

.........kkkk.
....kkkkknnnnk
..kknnnnnntnnk
.knnnnnnktnknk
knnnnnnnnktnnk
knnnnnnnnnkwnk
knntnnntnnnwkn
knnnnnnnnnkwkn
ktnnntnnnnkkwn
knntnnnnnnk.ww
ktnknkntntk.kk
.knnkkknnk....
.knnk.knnk....
.kttk.kttk....
.kkkk.kkkk....

......kkkkkk..
.kkkkkaaaaaak.
kaaakappaaaak.
kaaakappakkaak
kaaakappakwaak
kaaaakppaaaaak
kaaaaakyykkaak
kaaaaaakkykaak
kaaaaaakyykkak
kaaaaaakkk.kak
kaakkkaak..kk.
kaak.kaak.....
kwwk.kwwk.....
kkkk.kkkk.....
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Phosphatherium",
        "like": "56 million years ago",
        "says": "It's small. It's got no trunk. It's got ambition.",
        "is": "One of the first of the elephant family. It was only about the size of "
        "a large rock hyrax.",
        "facts": [
            "It looked more like a hyrax than an elephant. A hyrax is small, round "
            "and furry.",
            "Its bones were found in Morocco.",
            "The scratches on its teeth say that it mostly ate leaves.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Moeritherium",
        "like": "36 million years ago",
        "says": "Great-uncle Moe. He's never out of the bath.",
        "is": "A long, round animal, just over two feet tall. It probably lived like "
        "a hippo, in shallow water.",
        "facts": [
            "It was about 70 centimetres tall, and it weighed about 235 kilos. "
            "Solid.",
            "It wasn't our ancestor. It was a side branch, so it's more of a "
            "great-uncle.",
            "Its bones were found in Egypt, in a place that's a desert now.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Gomphotherium",
        "like": "about 15 million years ago",
        "says": "Four tusks. Two would've been fine, but it's a look.",
        "is": "Now it looks like family. It had four tusks: two on top, and two on a "
        "very long chin.",
        "facts": [
            "Its name means something like \"peg beast\". Nobody asked it.",
            "Most of its close family were about as big as an Asian elephant is today.",
            "Its family lived on every continent except Antarctica and Australia.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Woolly mammoth",
        "like": "in the Ice Age",
        "says": "It's got a coat like that, and it still complains.",
        "is": "A big, hairy cousin that lived in the cold. It had small ears, so that "
        "it didn't lose heat.",
        "facts": [
            "The last ones lived on Wrangel Island, near Russia, until about 3,700 "
            "years ago.",
            "The Great Pyramid was already hundreds of years old when the last "
            "mammoths died.",
            "Mammoths were closer family to Asian elephants than African elephants "
            "are.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Elephant",
        "like": "like me",
        "says": "It's me! I'd like to thank my ancestors, and the leaves.",
        "is": "The biggest animal on land, with the best nose there's ever been. I'm "
        "small for my age.",
        "facts": [
            "An elephant's trunk has up to 40,000 muscles. You've got just over 600 "
            "in your whole body.",
            "A baby elephant takes 22 months to arrive. No other mammal takes that "
            "long.",
            "There are more than 10 ways to tell an Asian elephant from an African "
            "one.",
        ],
    },
]

HONEST = (
    "A family tree isn't a ladder. It's more like a bush.\n\n"
    "Moeritherium and the mammoth aren't my grandparents. They're cousins, on "
    "branches that stopped. Mammoths and elephants lived at the same time.\n\n"
    "Nobody was trying to turn into an elephant, either. Each of them was good at "
    "being what it was.\n\n"
    "The scarf came later."
)
