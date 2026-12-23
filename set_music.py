"""August's pictures: the evolution of keeping music.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
loc.gov (phonograph), science.nasa.gov (Golden Record), mentalfloss.com (Walkman),
electronics.howstuffworks.com (CD), computerhistory.org (MP3)
"""

from month_art import cut_out

ABOUT = "the evolution of keeping music, from a sheet of tinfoil to a thousand songs"

PICTURES = cut_out(
    """
kkk...........
kyyk..........
kyyyk.........
kyoyyk........
kyooyykk......
kyoooyyykk....
kyooyykk.kk...
kyoyyk.kkaak..
kyyyk.kaaaaakk
kyyk.kaaaaaakt
kkk..kkkkkkkkk
....kttttttttk
...knnnnnnnnnk
...kkkkkkkkkkk

....kkkkkk....
..kkkkkkkkkk..
.kkkAAAAAkkkk.
.kkAkkkkkAkkk.
kkAkkkkkkkAkkk
kkAkkrrrrkAkkk
kkAkrrwwrrkAkk
kkAkrrwwrrkAkk
kkAkkrrrrkAkkk
kkkAkkkkkkAkkk
.kkkAAAAAAkkk.
.kkkkkkkkkkkk.
..kkkkkkkkkk..
....kkkkkk....

kkkkkkkkkkkkkk
kooooooooooook
kowwwwwwwwwwok
kowkkkkkkkkwok
kowwwwwwwwwwok
kookkkooookkok
kokwkkttkkwkok
kokkwkttkwkkok
kookkkkkkkkook
kooooooooooook
kookkkkkkkkook
kkkkkkkkkkkkkk

.....kkkk.....
...kkllllkk...
..kllwwllppk..
.kllwwllpppvk.
.klwwlllppvvk.
kllllkkkkvvvlk
kllllkwwkvvllk
kppllkwwkbbllk
kpppvkkkkbllwk
.kpvvbbllwwlk.
.kvvbbblwwllk.
..kbbbllwllk..
...kkllllkk...
.....kkkk.....

..kkkkkkkkkk..
..kwwwwwwwwk..
..kwkkkkkkwk..
..kwkllllkwk..
..kwklbblkwk..
..kwkllllkwk..
..kwkkkkkkwk..
..kwwwwwwwwk..
..kwwaaaawwk..
..kwaawwaawk..
..kwawkkwawk..
..kwawkkwawk..
..kwaawwaawk..
..kwwaaaawwk..
..kwwwwwwwwk..
..kkkkkkkkkk..
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Phonograph",
        "like": "1877",
        "says": "It said it back to me. I've apologised to it.",
        "is": "Before this, every sound was gone as soon as you'd heard it. This was "
        "the first one to say it back.",
        "facts": [
            "The first words that it played back were \"Mary had a little lamb\".",
            "It wrote the sound as dents in a sheet of tinfoil.",
            "Thomas Edison made it. People called him the Wizard of Menlo Park.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Record",
        "like": "",
        "says": "I like the crackle. It sounds like it's thinking.",
        "is": "The sound is one long, wobbly groove. A needle rides along it, and "
        "wobbles too.",
        "facts": [
            "There are two records in space. They left in 1977, on the two Voyager "
            "spacecraft.",
            "Those records say hello in 55 languages, with thunder, birds and music.",
            "They're made of copper, and they're covered in gold.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Cassette",
        "like": "like in a Walkman, 1979",
        "says": "It goes in my bag. It's been in there with a bun.",
        "is": "Music on a thin magnetic tape. It was small enough to walk around with.",
        "facts": [
            "Before the Walkman, nearly all music stayed at home. It went on sale in "
            "Japan in July 1979.",
            "Sony sold about 385 million tape Walkmans.",
            "In America, cassettes overtook records in 1983.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Compact disc",
        "like": "1982",
        "says": "It's shiny, and it's perfect, and I've put my foot on it.",
        "is": "Music turned into numbers, in tiny bumps. A laser reads them, so "
        "nothing touches it.",
        "facts": [
            "The bumps are in one long spiral. If you unrolled it, it would be about "
            "5 kilometres long.",
            "It starts in the middle and plays outwards. A record does it the other "
            "way round.",
            "One disc holds up to 74 minutes of music.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Music player",
        "like": "like the iPod, 2001",
        "says": "A thousand songs in a pocket. I've played one of them 900 times.",
        "is": "The music is only a file now. You could take all of it with you.",
        "facts": [
            "An MP3 is about a tenth of the size. It leaves out the sounds that you "
            "wouldn't notice.",
            "The man who made it tested it on one song, \"Tom's Diner\", because it "
            "was the hardest.",
            "The first iPod held 1,000 songs.",
        ],
    },
]

HONEST = (
    "These are in the right order in time, but newer didn't always mean better. An "
    "MP3 throws some of the sound away. The compact disc before it didn't.\n\n"
    "And people have gone back to buying records. They like the big covers, and "
    "having something to hold.\n\n"
    "I understand completely. I'm an elephant with a rail for scarves."
)
