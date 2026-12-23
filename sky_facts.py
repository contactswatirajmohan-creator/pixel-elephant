"""What each picture of a day is called, what it is in real space, and true facts.

Every fact was checked against its source on 23 December 2026. Add your own, but
check them first. "least" is how much of the day has to be done, and it goes with
the pictures in sky.py, so change them together.
"""

from datetime import date

KINDS = [
    {
        "least": 0,
        "name": "Protostar",
        "like": "",
        "means": "No ticks yet",
        "says": "It hasn't lit yet. I've got the matches ready.",
        "is": "A baby star. Gas and dust have fallen together into a ball, and it's "
        "getting hot, but the middle hasn't lit yet.",
        # science.nasa.gov/universe/stars
        "facts": [
            "A new star can take millions of years to light. Nobody calls it lazy.",
            "Stars form in cold clouds of gas and dust. Some are hundreds of light "
            "years across.",
            "A baby star gets its first heat from falling in on itself.",
        ],
    },
    {
        "least": 0.001,
        "name": "Red dwarf",
        "like": "",
        "means": "Under a quarter",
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
        "least": 0.25,
        "name": "Yellow dwarf",
        "like": "like our Sun",
        "means": "A quarter or more",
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
        "least": 0.45,
        "name": "Ice giant",
        "like": "like Neptune",
        "means": "About half",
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
        "least": 0.6,
        "name": "Gas giant",
        "like": "like Saturn",
        "means": "Most of them",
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
        "least": 0.8,
        "name": "Giant with moons",
        "like": "Saturn again, with company",
        "means": "Nearly all",
        "says": "Something's starting to pull.",
        "is": "A gas giant is so heavy that its gravity can hold on to a crowd of moons. "
        "Some of those are worlds of their own.",
        # science.nasa.gov/saturn/facts, science.nasa.gov/saturn/moons/titan/facts
        "facts": [
            "Saturn had 274 confirmed moons in March 2025. No other planet in our "
            "solar system comes close.",
            "Saturn's moon Titan is bigger than the planet Mercury.",
            "Titan has rain, rivers, lakes and seas. They're made of liquid methane, "
            "so leave your swimming things.",
            "Two of Saturn's moons, Titan and Enceladus, have an ocean hidden inside. "
            "Life could possibly manage there.",
        ],
    },
    {
        "least": 1,
        "name": "Black hole",
        "like": "",
        "means": "Every single one",
        "says": "Nothing got away from you. My hat's gone.",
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

NO_DAY = ("Only a dot", "Not a day with me yet")
REAL_ORDER = (
    "I put these in my order, not in space's order.\n\n"
    "Stars don't grow up into planets, and planets don't turn into black holes. Even "
    "the smallest star is much heavier than Saturn.\n\n"
    "A black hole comes from a huge star. Our Sun is too small for that. In about 5 "
    "billion years it swells into a red giant, and it ends as a white dwarf."
)


def kind_of(part):
    """Which of these a day is. Part is how much of it is done, from 0 to 1."""
    return [kind for kind in KINDS if part >= kind["least"]][-1]


def in_words(part):
    """Such as "GAS GIANT, like Saturn. It's got rings."."""
    kind = kind_of(part)
    like = f", {kind['like']}" if kind["like"] else ""
    return f"{kind['name'].upper()}{like}. {kind['says']}"


def fact_for(part, day):
    """One true thing about it. Each day has its own, and it stays the same."""
    facts = kind_of(part)["facts"]
    return "In real space: " + facts[date.fromisoformat(day).toordinal() % len(facts)]


def legend_pages():
    """The key comes first, and then a page for each one."""
    pages = [{"title": "What the pictures mean", "text": "", "legend": True}]
    for kind in KINDS:
        facts = "\n\n".join(kind["facts"][:3])
        text = f"{kind['is']}\n\n{facts}"
        pages.append({"title": kind["name"], "text": text, "sky": kind["least"]})
    pages.append({"title": "The honest bit", "text": REAL_ORDER})
    return [{"kind": "real space", **page} for page in pages]
