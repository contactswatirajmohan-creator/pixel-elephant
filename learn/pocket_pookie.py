"""Pocket Pookie: a tiny elephant that lives in the Terminal.

It's a toy to practise on. It can't touch the real Pookie pie or your data.
"""

import random

HOW_MANY = 5  # how many things he does before he goes home

LINES = {
    "standing": ["Standing. It's what I do.", "I'm not waiting for you. I'm near you."],
    "walking": ["Going for a walk. Four metres. Pack light."],
    "napping": ["Zzz.", "Zzz. Soup. Zzz."],
}

# Which moods can follow each mood. A bigger number means more likely.
NEXT_MOODS = {
    "standing": {"walking": 3, "napping": 1},
    "walking": {"standing": 1},
    "napping": {"standing": 1},
}


def pick(options):
    """Choose one at random. Bigger numbers are chosen more often."""
    return random.choices(list(options), weights=options.values())[0]


def say(words):
    print("Pookie pie:", words)


name = input("What's your name? ")
if name == "":
    say("No name? Mysterious. I respect it.")
else:
    say(f"{name}. I'll remember that. For about a minute.")

mood = "standing"
for turn in range(HOW_MANY):
    say(random.choice(LINES[mood]))
    mood = pick(NEXT_MOODS[mood])

say("That's my shift done. Goodbye.")
