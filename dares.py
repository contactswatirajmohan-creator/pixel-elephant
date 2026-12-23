"""One small brave thing a day, and what's behind each door. Change these freely.

There are five kinds, and each kind has its own colour of door. They come from
people who study luck: meet people, show your work, try things, say thank you,
and make something out of what went wrong.
"""

DARES = {
    "hello": [
        "Say hello to someone you've lost touch with",
        "Ask someone how they really are, and wait for the answer",
        "Answer a message you've been putting off",
        "Introduce two people who should know each other",
        "Ask someone what they're working on",
        "Learn the name of someone you see all the time",
        "Write to someone whose work you like",
    ],
    "show": [
        "Show someone something unfinished",
        "Tell someone what you're looking for",
        "Ask for something you'd like, nicely",
        "Tell someone one thing you're good at",
        "Ask one person for advice",
        "Share something you learned this week",
    ],
    "try": [
        "Go a different way than usual",
        "Taste something you've never tried",
        "Read one page about something you know nothing about",
        "Sit somewhere you don't usually sit",
        "Find one event near you that sounds interesting",
        "Be a beginner at something for ten minutes",
        "Ask a question that you think is too simple",
    ],
    "thank": [
        "Thank someone, and say exactly what for",
        "Tell someone about a thing they did that stuck with you",
        "Give a compliment that took some thought",
        "Tell one person that they helped you get here",
        "Recommend somebody's work to somebody else",
    ],
    "turn": [
        "Find one use for something that went wrong",
        "Write down one thing that a 'no' taught you",
        "Try again at something that didn't work the first time",
        "Tell someone about a mistake, as a funny story",
        "Fix one small thing that keeps annoying you",
    ],
}

# Ideas that go with a kind of big goal. The kinds are the ones in breakdown.py.
FOR_GOALS = {
    "write": {
        "Read one page of yours to someone": "show",
        "Write to an author about a line you loved": "hello",
        "Write a page in a place you've never written": "try",
        "Find one use for a page you threw away": "turn",
    },
    "work": {
        "Ask someone how they got the job they have": "hello",
        "Tell one person exactly what job you want": "show",
        "Write to someone you used to work with": "hello",
        "Apply for one that feels a bit too big": "try",
        "Ask for one thing to improve, after a no": "turn",
    },
    "business": {
        "Tell a stranger what you're making": "show",
        "Ask someone what they'd pay for it": "show",
        "Write to someone two years ahead of you": "hello",
        "Thank an early customer or helper by name": "thank",
    },
    "money": {
        "Ask for a better price, once, politely": "show",
        "Ask someone how they learned about money": "hello",
        "Offer to do one thing you're good at, for pay": "show",
        "Read one page about how pay works in your field": "try",
    },
    "health": {
        "Ask someone to go for a walk with you": "hello",
        "Try a class where you know nobody": "try",
        "Tell someone what you're trying to change": "show",
        "Do the thing you quit, for five minutes": "turn",
    },
    "learn": {
        "Ask someone to teach you one small thing": "hello",
        "Explain what you learned to a friend": "show",
        "Write to someone who teaches it": "hello",
        "Show someone your worst mistake so far": "turn",
    },
    "people": {
        "Invite someone, with a day and a place": "hello",
        "Be the one who writes first": "hello",
        "Tell a friend what they mean to you": "thank",
        "Mend one small thing between you": "turn",
    },
    "place": {
        "Ask someone what it's like to live there": "hello",
        "Walk down a street you've never been on": "try",
        "Tell three people what you're looking for": "show",
        "Thank a neighbour for something small": "thank",
    },
    "make": {
        "Show somebody the unfinished version": "show",
        "Ask a maker you like how they started": "hello",
        "Make a bad one on purpose": "try",
        "Turn a failed one into something else": "turn",
    },
}

NAMES = {
    "hello": "Say hello",
    "show": "Show yourself",
    "try": "Try something",
    "thank": "Say thank you",
    "turn": "Turn it round",
}

WHY = {
    "hello": "Good news mostly travels by people, and often by people you don't know "
    "very well. They're usually gladder to hear from you than you'd guess.",
    "show": "Nobody can help with something they've never seen. It doesn't need to be "
    "finished. Finished things are harder to join in with.",
    "try": "Do what you always do, and you'll meet who you always meet. I like them. "
    "But there are others.",
    "thank": "People tend to guess that it'll be awkward. It mostly isn't, and it "
    "means more than you'd think.",
    "turn": "It's already gone wrong. You've paid for it. You may as well take "
    "something home.",
}

COLOURS = {
    "hello": "#e8b0b8",
    "show": "#f6c844",
    "try": "#4fa3ae",
    "thank": "#a8424a",
    "turn": "#9a7ac8",
}

BEHIND = [
    "A corridor, with one coat on a hook. It's your size. There's a train ticket "
    "in the pocket, and it hasn't been used.",
    "A kitchen. Somebody has laid two places, and is pretending that they didn't.",
    "Just a garden. But the gate at the far end was open, and I don't think that "
    "it was open yesterday.",
    "A very small band, rehearsing. They stopped when I looked in. Then they "
    "started again, louder.",
    "A staircase, going up. I could hear people laughing. The good sort, where "
    "somebody is trying to stop.",
    "The sea. No warning at all. I've got sand in my scarf.",
    "An empty office, and a desk with your name on it. The chair was still turning.",
    "Another door. I respect that.",
    "A cat, who said, \"Finally.\" That's all I got.",
    "A long table, and a card that said BACK IN A MINUTE, in the sort of "
    "handwriting you'd like to meet.",
    "A room full of clocks. All of them wrong, and all very cheerful about it.",
    "A letter, half written. It begins, \"You don't know me yet.\"",
    "Somebody else's birthday. They gave me cake. I've been thinking about them "
    "ever since.",
    "A lighthouse keeper, eating toast. She said that she'd seen your light, and "
    "had wondered who it was.",
    "A map of somewhere I've never been, with a pin in it. The pin was warm.",
    "A shop that only sells left gloves. The owner says that the right person will "
    "come in. He isn't worried. He's never been worried.",
    "A field at night, and about a thousand fireflies, all very bad at hiding.",
    "A piano, with one key held down. Somebody is keeping the note for you.",
    "A hall full of empty chairs, and a sign: AUDITIONS. COME AS YOU ARE.",
    "A window, and through the window, us. From the outside, it looks like a "
    "lovely evening.",
]
