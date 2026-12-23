"""April's pictures: the evolution of artificial intelligence.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
news.cornell.edu, spectrum.ieee.org (ELIZA, Deep Blue), ibm.com/history,
wikipedia.org (AlexNet), livescience.com, developers.google.com
"""

from month_art import cut_out

ABOUT = (
    "the evolution of artificial intelligence, from telling left from right to having "
    "a chat"
)

PICTURES = cut_out(
    """
kkkkkkkkkkkkkk
kAAAAAAAAAAAAk
kAkkkkkkkkkkAk
kAkyk.kykkykAk
kAkkykkkykkkAk
kAkykkykkkykAk
kAkkkkkkkkkkAk
kAAAAAAAAAAAAk
kakbkrkbkrkbak
kaaaaaaaaaaaak
karararararaak
kaaaaaaaaaaaak
kkkkkkkkkkkkkk
.kk........kk.

..kkkkkkkkkk..
.kaaaaaaaaaak.
.kakkkkkkkkak.
.kakgggkkkkak.
.kakkkkkkkkak.
.kakggkggkkak.
.kakkkkkkkkak.
.kakgkkkkkkak.
.kakkkkkkkkak.
.kaaaaaaaaaak.
..kkkkkkkkkk..
.kaaaaaaaaaak.
kawawawawawaak
kaaaaaaaaaaaak
kkkkkkkkkkkkkk

......kk......
......kk......
....kkkkkk....
......kk......
...kk.kk.kk...
..kddkkkkddk..
..kdbbddbbdk..
..kdbbbbbbdk..
...kdbbbbdk...
....kkkkkk....
....kdbbdk....
....kdbbdk....
...kdbbbbdk...
..kkkkkkkkkk..
..kddddddddk..
..kkkkkkkkkk..

kkkkkkkkkkkkkk
kllllllllllllk
klkllllllkyylk
klkkllllkkyylk
klkookkookllk.
klkooooookllk.
klkokookokgggk
klkoopppokgggk
kgkoookoookggk
kggkoooookgggk
kgkoooooookggk
kgkooooooookgk
kkkkkkkkkkkkkk

.kkkkkkkkkkkk.
kvvvvvvvvvvvvk
kvwwwwwwwwvvvk
kvvvvvvvvvvvvk
kvwwwwwwwwwwvk
kvvvvvvvvvvvvk
kvwwwwwvyyvvvk
kvvvvvvvyyvvvk
.kkkvvkkkkkkk.
...kvkklllllk.
...kk.klklklk.
......klllllk.
.......kkkkkk.
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "The first learner",
        "like": "like the Perceptron, 1958",
        "says": "It knows left from right. That's more than some.",
        "is": "A program that wasn't told the answer. It guessed, got corrected, and "
        "got better.",
        "facts": [
            "It learned to tell cards marked on the left from cards marked on the "
            "right, after 50 tries.",
            "It ran on a computer that weighed 5 tons and filled a room.",
            "A newspaper said that it was made to read, and \"grow wiser\". That was "
            "in 1958.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "The first chatbot",
        "like": "like ELIZA, 1966",
        "says": "\"How do you feel about that?\" it says. About everything.",
        "is": "It looked for a word that you'd used, and turned it into a question. "
        "It didn't understand any of it.",
        "facts": [
            "Its maker's own secretary asked him to leave the room, so that she could "
            "talk to it alone.",
            "It was only about 200 lines of code. I'm longer than that.",
            "It was made to answer like a therapist, who hands your own words back to "
            "you.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Chess computer",
        "like": "like Deep Blue, 1997",
        "says": "It's thought about it 200 million times. It's moved a pawn.",
        "is": "It didn't learn like the others. It checked an enormous number of "
        "moves, very fast.",
        "facts": [
            "Deep Blue could check 200 million chess positions every second.",
            "It lost to the world champion, Garry Kasparov, in 1996. It came back in "
            "1997, and won.",
            "It lived in two towers, each about two metres tall.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Picture reader",
        "like": "like AlexNet, 2012",
        "says": "It can tell what's in a photo. It says I'm a \"grey sofa\".",
        "is": "A network that learned from photos, a bit like lots of tiny "
        "Perceptrons joined together.",
        "facts": [
            "It learned from 1.2 million photos.",
            "It was trained in a student's bedroom, at his parents' house.",
            "Learning took it five or six days.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Talking AI",
        "like": "like ChatGPT",
        "says": "It's read nearly everything, and it still asked how I was.",
        "is": "It guesses what comes next, a little bit at a time, until the guesses "
        "make an answer.",
        "facts": [
            "Some have hundreds of billions of little settings inside, all found by "
            "learning.",
            "Sometimes they make things up, and sound very sure. It's called "
            "\"hallucinating\".",
            "ChatGPT opened in November 2022. A million people had tried it in less "
            "than a week.",
        ],
    },
]

HONEST = (
    "These are in the right order in time. But AI didn't grow smoothly. Twice, people "
    "got so disappointed that the money stopped. They called it an \"AI winter\".\n\n"
    "And nobody agrees if a machine like this understands anything. Clever people "
    "argue about it over dinner.\n\n"
    "In case you're wondering, I'm not one of these. I'm a lot of sentences that were "
    "written down, and a scarf."
)
