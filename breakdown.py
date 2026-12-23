"""Ideas for breaking a big goal into pieces. Change these freely.

There is no AI in here. He looks for a word he knows in your goal, picks the
kind of goal it sounds like, and offers these. You can always change the kind.
"""

# The words that give each kind away. The first kind that matches wins.
SOUNDS_LIKE = {
    "write": ["write", "book", "blog", "novel", "essay", "publish", "newsletter"],
    "work": ["job", "career", "work", "role", "promotion", "hired", "interview"],
    "business": ["business", "startup", "company", "clients", "launch", "founder"],
    "money": ["money", "earn", "save", "million", "debt", "invest", "rich", "salary"],
    "health": ["health", "fit", "run", "marathon", "gym", "sleep", "strong", "weight"],
    "learn": ["learn", "study", "language", "degree", "course", "exam", "code"],
    "people": ["friend", "family", "love", "partner", "community", "parent"],
    "place": ["move", "house", "home", "garden", "travel", "country", "city", "flat"],
    "make": ["make", "build", "paint", "music", "film", "art", "design", "app"],
}

NAMES = {
    "write": "writing",
    "work": "work",
    "business": "a business",
    "money": "money",
    "health": "health",
    "learn": "learning",
    "people": "people",
    "place": "a place to be",
    "make": "making things",
    "other": "something else",
}

# For each kind: pieces that fit in a month, and first steps for each piece
PIECES = {
    "write": {
        "Finish a rough first chapter": [
            "Write the worst first page on purpose",
            "List the five things that must happen",
            "Write for 20 minutes, three times",
        ],
        "Find out what it's about": [
            "Say it in one sentence",
            "Write down who it's for",
            "Read the first page of three like it",
        ],
        "Write a little, most days": [
            "Pick a time and a place for it",
            "Write 200 words",
            "Decide what counts on a bad day",
        ],
        "Let somebody read something": [
            "Choose one piece that's nearly ready",
            "Pick the reader who'll be kind and honest",
            "Send it with one question",
        ],
    },
    "work": {
        "Work out what I'm looking for": [
            "Write down three jobs I'd be glad to get",
            "List what I won't put up with again",
            "Ask someone who does it what it's like",
        ],
        "Get my story ready": [
            "Update my CV with one real result",
            "Write three lines about what I do",
            "Ask someone to read both",
        ],
        "Send five good applications": [
            "Make a list of ten places",
            "Finish the first one, however slowly",
            "Set two hours a week for this",
        ],
        "Talk to people in the field": [
            "List five people I could write to",
            "Write to the easiest one",
            "Prepare three questions",
        ],
        "Practise for interviews": [
            "Say one answer out loud",
            "Write down two stories that show my work",
            "Do a practice one with a friend",
        ],
    },
    "business": {
        "Find out if anyone wants it": [
            "Write down who it's for",
            "Ask three of them about the problem",
            "Write down what they said, word for word",
        ],
        "Make the smallest version": [
            "Cut it down to one thing it does",
            "List what's missing",
            "Show it to one person, unfinished",
        ],
        "Get one paying customer": [
            "Decide on a price, for now",
            "List ten people who might buy",
            "Ask the first one",
        ],
        "Know my numbers": [
            "List what it costs each month",
            "Work out how many sales cover that",
            "Look at it on the same day each week",
        ],
    },
    "money": {
        "Know where my money goes": [
            "Look through last month's spending",
            "Sort it into five groups",
            "Pick one group to change",
        ],
        "Find one more way to earn": [
            "List what people already ask me for",
            "Pick the easiest to charge for",
            "Offer it to one person",
        ],
        "Ask for what I'm worth": [
            "Find out what others are paid for this",
            "Write down three things I've done",
            "Set a date for the conversation",
        ],
        "Put something aside": [
            "Choose an amount that won't hurt",
            "Set it up to happen by itself",
            "Decide what it's for",
        ],
        "Say what the number is for": [
            "Write down what I'd do with it",
            "Work out what that costs in a year",
            "Choose the part I could start now",
        ],
    },
    "health": {
        "Move three times a week": [
            "Pick the kind I don't dread",
            "Choose the days",
            "Do the ten minute version once",
        ],
        "Sleep a bit better": [
            "Pick a time to stop looking at screens",
            "Charge the phone in another room",
            "Try it for three nights",
        ],
        "Cook more than I order": [
            "Choose three easy meals",
            "Buy what they need",
            "Cook one twice as big",
        ],
        "Book what I've been putting off": [
            "Write down which appointments",
            "Book the first one",
            "Write down what I want to ask",
        ],
    },
    "learn": {
        "Get through the basics": [
            "Choose one course or book, not three",
            "Do the first lesson",
            "Pick two times a week for it",
        ],
        "Use it for something real": [
            "Think of one tiny project",
            "Do the first hour of it",
            "Write down where I got stuck",
        ],
        "Learn with somebody": [
            "Find one group or one person",
            "Say hello",
            "Explain one thing I've learned",
        ],
        "Get ready for the test": [
            "Find an old paper",
            "Do one part, with the clock on",
            "List the three weakest topics",
        ],
    },
    "people": {
        "See people more often": [
            "List five people I miss",
            "Write to one of them",
            "Put one date in the diary",
        ],
        "Meet somebody new": [
            "Find one thing to go to",
            "Ask someone to come along",
            "Go, even if it's only for an hour",
        ],
        "Look after the ones I've got": [
            "Write down the birthdays",
            "Ask one person how they really are",
            "Plan one small nice thing",
        ],
    },
    "place": {
        "Work out what I want": [
            "List three things it must have",
            "List three it can do without",
            "Spend an hour somewhere like it",
        ],
        "Find out what it takes": [
            "Work out what it would cost",
            "Ask someone who has done it",
            "Write down the first real obstacle",
        ],
        "Make this place nicer now": [
            "Fix the thing that bothers me most",
            "Clear one corner",
            "Bring in something that's alive",
        ],
        "Plan one trip": [
            "Choose between two places",
            "Look at dates and prices",
            "Tell somebody about it",
        ],
    },
    "make": {
        "Finish something small": [
            "Pick the smallest idea on the list",
            "Work on it for 25 minutes",
            "Decide what 'finished' means",
        ],
        "Show my work": [
            "Choose three pieces I like",
            "Put them in one place",
            "Send it to one person",
        ],
        "Make time for it": [
            "Choose two evenings",
            "Leave everything ready the night before",
            "Do ten minutes, whatever happens",
        ],
        "Get better at one part": [
            "Name the part that lets me down",
            "Copy somebody good, just to learn",
            "Do it again without looking",
        ],
    },
    "other": {
        "Work out what it looks like": [
            "Describe the day it comes true",
            "Write down what I have already",
            "Name the biggest thing in the way",
        ],
        "Do the smallest real part": [
            "Find the part that takes an hour",
            "Do that part",
            "Write down what I learned",
        ],
        "Ask somebody who's done it": [
            "Find two people who have",
            "Write to one of them",
            "Ask what they'd do first",
        ],
        "Clear the way": [
            "List what keeps getting in the way",
            "Move one of those things",
            "Say no to one thing this week",
        ],
    },
}

QUESTIONS = (
    "Big goals don't fit in a month. Pieces of them do. Three questions that "
    "help:\n\n"
    "1. If this were clearly closer by the end of the month, what would you see?\n\n"
    "2. What's the part that everything else is waiting for?\n\n"
    "3. Which piece could you finish even in a bad month? Take that one.\n\n"
    "Pick one on the left and change the words later, or write your own. Mine are "
    "only guesses. I'm an elephant."
)


def kind_of(goal):
    """The kind you chose, or else what your words sound like."""
    if goal.get("kind") in PIECES:
        return goal["kind"]
    words = "".join(c if c.isalpha() else " " for c in goal["name"].lower()).split()
    for kind, signs in SOUNDS_LIKE.items():
        if any(word in ways_to_say(sign) for sign in signs for word in words):
            return kind
    return "other"


def ways_to_say(sign):
    """"write" is also "writes" and "writing", and "run" is also "running"."""
    without_e = sign.removesuffix("e")
    return sign, sign + "s", sign + "ing", without_e + "ing", sign + sign[-1] + "ing"


def next_kind(kind):
    kinds = list(PIECES)
    return kinds[(kinds.index(kind) + 1) % len(kinds)]


def pieces(kind):
    return list(PIECES[kind])


def steps_for(name, kind):
    """First steps for this piece, or for any piece like it."""
    for found in PIECES.values():
        if name in found:
            return found[name]
    return [steps[0] for steps in PIECES[kind].values()]
