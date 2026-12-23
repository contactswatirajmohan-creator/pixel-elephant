"""January's pictures: space dust, and then six planets, from small to big.

The shape is the same as in set_stars.py. Every fact was checked against its source
on 23 December 2026.
"""

ABOUT = "from space dust to Jupiter"

# Each letter is a colour, and a dot is nothing at all
COLOURS = {
    "k": "#2b2640",  # the outline
    "u": "#b9add2",
    "a": "#a39b98",  # Mercury's grey, and then darker
    "A": "#7f7779",
    "w": "#fdf8ea",
    "o": "#e07a45",  # Mars, and its darker parts
    "e": "#b4502f",
    "b": "#5b9fd6",  # the sea
    "d": "#3f74ad",
    "g": "#6fae5c",  # the land
    "n": "#4a72d8",  # Neptune: normal, light and dark
    "l": "#8fb4f2",
    "N": "#3352a8",
    "s": "#ead08f",  # Saturn, darker, and its rings
    "S": "#cda65f",
    "r": "#a5814f",
    "c": "#f3e3c3",  # Jupiter: cream, brown and the red spot
    "t": "#cf9a6b",
    "R": "#cf4b34",
}
DUST = [
    *[""] * 3,
    "........u.....",
    "...u..........",
    "......uu...u..",
    "....u...u.....",
    "..u...uuu.u...",
    ".....u.uu.....",
    "...u.....u..u.",
    ".......u......",
    ".....u....u...",
    "..............",
    "....u..u......",
]
MERCURY = [
    *[""] * 5,
    "......kk......",
    ".....kaak.....",
    "....kaAaak....",
    "....kaaaAk....",
    ".....kAak.....",
    "......kk......",
]
MARS = [
    *[""] * 4,
    ".....kkkk.....",
    "....kwwook....",
    "...koooeook...",
    "...kooeeook...",
    "...kooooeok...",
    "...keooeeek...",
    "....kooeek....",
    ".....kkkk.....",
]
EARTH = [
    *[""] * 3,
    "....kkkkkk....",
    "...kwwwbbbk...",
    "..kbbggbbbbk..",
    "..kbggggbgbk..",
    "..kbggggbbgk..",
    "..kbbggbbggk..",
    "..kbbgbbbgdk..",
    "..kbbgbbbddk..",
    "...kbbbwwdk...",
    "....kkkkkk....",
]
NEPTUNE = [
    *[""] * 2,
    "....kkkkkk....",
    "..kknnnnnnkk..",
    "..knllnnnnnk..",
    ".knllnnnnnnnk.",
    ".knlnnnnnllnk.",
    ".knnnnnnnnnNk.",
    ".knnNNnnnnnNk.",
    ".knNNNNnnnNNk.",
    ".knnNNnnnnNNk.",
    "..knnnnnnNNk..",
    "..kknnnNNNkk..",
    "....kkkkkk....",
]
SATURN = [
    *[""] * 2,
    "....kkkkkk....",
    "...kssssssk...",
    "..kssssssssk..",
    "..kSSSSSSSSkrr",
    ".kssssssssrrrr",
    ".kssssssrrrrr.",
    ".ksssrrrrrrsk.",
    ".rrrrrrrsssSk.",
    "rrrrrSSSSSSSk.",
    "rrkssssssssk..",
    "..ksssssssSk..",
    "...kSSSSSSk...",
    "....kkkkkk....",
]
JUPITER = [
    "",
    "....kkkkkk....",
    "..kkcccccckk..",
    ".kcccccccccck.",
    ".ktttttttttttk",
    "kccccccccccctk",
    "ktttttttttttek",
    "ktttttttttttek",
    "kccccccccccctk",
    "kcccccccRRRctk",
    "kttttttRRRRRek",
    "kttttttcRRRtek",
    ".kcccccccccck.",
    ".kttttttttttk.",
    "..kkcccccckk..",
    "....kkkkkk....",
]
KINDS = [
    {
        "least": 0,
        "picture": DUST,
        "name": "Space dust",
        "like": "",
        "means": "No ticks yet",
        "says": "It's only dust so far. So was Jupiter.",
        "is": "Where every planet begins. Gas and dust go round a young star, in a big "
        "disk with the shape of a donut.",
        # science.nasa.gov/exoplanets/how-do-planets-form
        "facts": [
            "Bits of dust bump into each other. If the bump is gentle enough, they "
            "stick, and grow like a snowball.",
            "Dust becomes pebbles, and pebbles become rocks. The rocks build planets.",
            "A rocky planet may take tens of millions of years to make. Nobody asks it "
            "how it's getting on.",
        ],
    },
    {
        "least": 0.001,
        "picture": MERCURY,
        "name": "Mercury",
        "like": "",
        "means": "Under a quarter",
        "says": "It's the smallest planet, and the fastest. Don't underestimate it.",
        "is": "The smallest planet, and the closest to the Sun. It's only a little "
        "bigger than our Moon.",
        # science.nasa.gov/mercury/facts
        "facts": [
            "Mercury goes faster than any other planet: about 47 kilometres every "
            "second.",
            "A year on Mercury is only 88 of our days.",
            "Mercury reaches 430 degrees Celsius in the day, and minus 180 at night. "
            "It has almost no air to keep the heat in.",
        ],
    },
    {
        "least": 0.25,
        "picture": MARS,
        "name": "Mars",
        "like": "",
        "means": "A quarter or more",
        "says": "It's a bit rusty, but it's a whole planet.",
        "is": "A cold, rocky planet, about half as wide as the Earth.",
        # science.nasa.gov/mars/facts
        "facts": [
            "Mars is red because of rust. There's iron in its rocks and its dust.",
            "Mars has the biggest volcano in the solar system. It's called Olympus "
            "Mons.",
            "A day on Mars is about 24.6 hours. That's the lie-in you wanted.",
            "Mars has two small moons, called Phobos and Deimos. NASA says they look "
            "like potatoes.",
        ],
    },
    {
        "least": 0.45,
        "picture": EARTH,
        "name": "Earth",
        "like": "",
        "means": "About half",
        "says": "I know this one! I keep all my things there.",
        "is": "The biggest of the rocky planets, and the only place we know of where "
        "anything lives.",
        # science.nasa.gov/earth/facts
        "facts": [
            "Sea covers about 71% of the Earth.",
            "The Earth's longest chain of mountains is under the sea. It's four times "
            "longer than the Andes, the Rockies and the Himalayas together.",
            "The word \"Earth\" is about 1,000 years old. It only means \"the "
            "ground\".",
        ],
    },
    {
        "least": 0.6,
        "picture": NEPTUNE,
        "name": "Neptune",
        "like": "",
        "means": "Most of them",
        "says": "It's a long way out. You've come a long way.",
        "is": "The furthest planet from the Sun. It's cold, dark and very windy, and "
        "about four times wider than the Earth.",
        # science.nasa.gov/neptune/facts
        "facts": [
            "Neptune has 16 known moons. The biggest one, Triton, goes round the wrong "
            "way.",
            "A spacecraft called Voyager 2 flew past Neptune in 1989. It saw a storm "
            "big enough to hold the whole Earth.",
            "Neptune has rings too. There are at least five, and they're very hard to "
            "see.",
        ],
    },
    {
        "least": 0.8,
        "picture": SATURN,
        "name": "Saturn",
        "like": "",
        "means": "Nearly all",
        "says": "It dressed up for this.",
        "is": "A giant ball of gas with bright rings. It's about nine times wider than "
        "the Earth, and that's without the rings.",
        # science.nasa.gov/saturn/facts
        "facts": [
            "You couldn't stand on Saturn. It has no real ground.",
            "Saturn's rings may be bits of comets, asteroids and broken moons.",
            "There's a wind at the top of Saturn that blows in a shape with six sides.",
        ],
    },
    {
        "least": 1,
        "picture": JUPITER,
        "name": "Jupiter",
        "like": "",
        "means": "Every single one",
        "says": "The biggest there is. I've had to stand further back.",
        "is": "The biggest planet we have. It's about 11 times wider than the Earth.",
        # science.nasa.gov/jupiter/jupiter-facts
        "facts": [
            "Jupiter's red spot is a storm. It's bigger than the Earth, and people "
            "have watched it for more than 300 years.",
            "If Jupiter were hollow, 1,000 Earths would fit inside.",
            "Jupiter has the shortest day of all the planets. It takes under 10 hours.",
            "Jupiter has rings as well. They're so dark that nobody saw them until "
            "1979.",
        ],
    },
]
# science.nasa.gov/solar-system/planet-sizes-and-locations-in-our-solar-system
HONEST = (
    "This is the real order, from the smallest planet to the biggest.\n\n"
    "I left two out. Venus is almost as wide as the Earth, and Uranus is a tiny bit "
    "wider than Neptune. They've both written to me about it.\n\n"
    "One planet doesn't turn into the next one. Each of them grew out of the dust by "
    "itself."
)
