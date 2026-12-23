"""December's pictures: a star, then a planet, and a black hole when it's all done.

Every set of pictures has the same shape: ABOUT, COLOURS, KINDS and HONEST. A kind
is one picture with its real name and true facts. There are always five, and each one
is for another 20% of the day. Every fact was checked against its source on 23
December 2026. Add your own, but check them first.
"""

ABOUT = "from a small star to a black hole"

# k is the outline, y is starlight and w is the brightest part. A small star is
# cooler than a big one, so it's red: e is red, and o is orange.
SMALL_STAR = [
    *[""] * 5,
    "......kk......",
    ".....keek.....",
    "....keooek....",
    "....keooek....",
    ".....keek.....",
    "......kk......",
]
BIG_STAR = [
    *[""] * 2,
    "......kk......",
    ".....kyyk.....",
    ".....kyyk.....",
    "....kyyyyk....",
    ".kkkkywwykkkk.",
    "kyyyywwwwyyyyk",
    "kyyyywwwwyyyyk",
    ".kkkkywwykkkk.",
    "....kyyyyk....",
    ".....kyyk.....",
    ".....kyyk.....",
    "......kk......",
]
# b is blue, l is light and d is dark
PLANET = [
    *[""] * 3,
    "....kkkkkk....",
    "...kbbbbbbk...",
    "..kbllbbbbbk..",
    "..kblbbbbbdk..",
    "..kbbbbbdddk..",
    "..kdddbbbbbk..",
    "..kbbbbbbddk..",
    "...kbbbdddk...",
    "....kkkkkk....",
]
# p is purple, q is darker, and r is the ring
RINGED = [
    *[""] * 2,
    "....kkkkkk....",
    "...kppppppk...",
    "..kpllppppqk..",
    "..kplppppqqkrr",
    "..kppppppqqrrr",
    "..kppppprrrrr.",
    ".rrrrrrrrrqqk.",
    "rrrrrrpppqqqk.",
    "rrkpppppqqqk..",
    "...kppqqqqk...",
    "....kkkkkk....",
]
# e is the edge of the glow, o is orange, and k is nothing at all
BLACK_HOLE = [
    ".....eooe.....",
    "...eoyyyyoe...",
    "..eoykkkkyoe..",
    ".eoykkkkkkyoe.",
    ".oykkkkkkkkyo.",
    "eoykkkkkkkkyoe",
    "oykkkkkkkkkkyo",
    "oykkkkkkkkkkyo",
    "yyyyyyyyyyyyyy",
    "wwwwwwwwwwwwww",
    "yyyyyyyyyyyyyy",
    "eoykkkkkkkkyoe",
    ".eoykkkkkkyoe.",
    "..eoykkkkyoe..",
    "...eoyyyyoe...",
    ".....eooe.....",
]
COLOURS = {
    "k": "#2b2640",
    "y": "#f6c844",
    "w": "#fff3b8",
    "b": "#5b9fd6",
    "l": "#c6e4f7",
    "d": "#3f74ad",
    "p": "#a77fd0",
    "q": "#7a56a8",
    "r": "#f0a24a",
    "e": "#d9553f",
    "o": "#f28a3c",
}
KINDS = [
    {
        "picture": SMALL_STAR,
        "name": "Red dwarf",
        "like": "",
        "says": "Small, but it'll outlast everybody.",
        "is": "The smallest kind of star that burns steadily, and the most common. It "
        "uses its fuel very, very slowly.",
        # science.nasa.gov/universe/stars/types, space.com/23772-red-dwarf-stars.html
        "facts": [
            "About three in every four stars in our galaxy are red dwarfs.",
            "A red dwarf can burn for trillions of years. The whole universe is only "
            "about 14 billion years old.",
            "The nearest star to the Sun is a red dwarf called Proxima Centauri. It's "
            "too dim to see without a telescope.",
        ],
    },
    {
        "picture": BIG_STAR,
        "name": "Yellow dwarf",
        "like": "like our Sun",
        "says": "I've put my sunglasses on.",
        "is": "The kind of star that our Sun is. \"Dwarf\" sounds small, but the Sun is "
        "about 100 times wider than the Earth.",
        # science.nasa.gov/sun/facts
        "facts": [
            "The Sun is 99.8% of everything in our solar system, by mass. We're in "
            "the other bit.",
            "The Sun goes round the galaxy too. One lap takes about 230 million years.",
            "The Sun is about 4.6 billion years old, with about 5 billion to go.",
            "The middle of the Sun is about 15 million degrees Celsius.",
        ],
    },
    {
        "picture": PLANET,
        "name": "Ice giant",
        "like": "like Neptune",
        "says": "It's got weather and everything.",
        "is": "A big, far away planet. The \"ice\" is really a hot, thick fluid of water, "
        "methane and ammonia, round a small rocky core.",
        # science.nasa.gov/neptune/facts
        "facts": [
            "Neptune was the first planet to be found with maths. Someone worked out "
            "where it had to be, and there it was.",
            "One year on Neptune is about 165 of ours. In 2011 it finished its first "
            "lap since we found it, in 1846.",
            "Sunlight takes about four hours to get to Neptune.",
            "Neptune is the windiest world in our solar system.",
        ],
    },
    {
        "picture": RINGED,
        "name": "Gas giant",
        "like": "like Saturn",
        "says": "It's got rings. That's when you know it's serious.",
        "is": "A huge planet made mostly of hydrogen and helium. We have two of them: "
        "Jupiter, and Saturn with its rings.",
        # science.nasa.gov/saturn/facts
        "facts": [
            "Saturn's rings are billions of bits of ice and rock. Some are only dust, "
            "and some are as big as a house.",
            "Saturn's main rings are only about 10 metres thick.",
            "Saturn is less dense than water. No other planet in our solar system is.",
            "A day on Saturn lasts under 11 hours. A year there is about 29 of ours.",
        ],
    },
    {
        "picture": BLACK_HOLE,
        "name": "Black hole",
        "like": "",
        "says": "It pulls everything in. My hat's gone.",
        "is": "What can be left when a huge star dies. Its gravity is so strong that "
        "nothing gets back out, not even light.",
        # science.nasa.gov/universe/black-holes, livescience.com (black hole facts)
        "facts": [
            "The bright ring is real. It's gas and dust, glowing as it goes round, and "
            "it's called an accretion disk.",
            "Black holes don't suck things in like a vacuum cleaner. That's a myth.",
            "The nearest black hole we know of is Gaia BH1. It's about 1,500 light "
            "years away. That's a good distance.",
            "There's a giant black hole in the middle of our own galaxy. It's called "
            "Sagittarius A*.",
            "Falling in would stretch you out like pasta. The real word for it is "
            "\"spaghettification\".",
        ],
    },
]

HONEST = (
    "I put these in my order, not in space's order.\n\n"
    "Stars don't grow up into planets, and planets don't turn into black holes. Even "
    "the smallest star is much heavier than Saturn.\n\n"
    "A black hole comes from a huge star. Our Sun is too small for that. In about 5 "
    "billion years it swells into a red giant, and it ends as a white dwarf."
)
