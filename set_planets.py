"""January's pictures: five planets, from small to big.

The shape is the same as in set_stars.py. Every fact was checked against its source
on 23 December 2026.
"""

ABOUT = "from Mercury to Jupiter"

# Each letter is a colour, and a dot is nothing at all
COLOURS = {
    "k": "#2b2640",  # the outline
    "a": "#a39b98",  # Mercury's grey, and then darker
    "A": "#7f7779",
    "w": "#fdf8ea",
    "o": "#e07a45",  # Mars, and its darker parts
    "e": "#b4502f",
    "b": "#5b9fd6",  # the sea
    "d": "#3f74ad",
    "g": "#6fae5c",  # the land
    "s": "#ead08f",  # Saturn, darker, and its rings
    "S": "#cda65f",
    "r": "#a5814f",
    "c": "#f3e3c3",  # Jupiter: cream, brown and the red spot
    "t": "#cf9a6b",
    "R": "#cf4b34",
}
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
        "picture": MERCURY,
        "name": "Mercury",
        "like": "",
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
        "picture": MARS,
        "name": "Mars",
        "like": "",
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
        "picture": EARTH,
        "name": "Earth",
        "like": "",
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
        "picture": SATURN,
        "name": "Saturn",
        "like": "",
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
        "picture": JUPITER,
        "name": "Jupiter",
        "like": "",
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
    "I left three out: Venus, Neptune and Uranus. They've all written to me about "
    "it.\n\n"
    "One planet doesn't turn into the next one. Each of them grew by itself, out of "
    "gas and dust."
)
