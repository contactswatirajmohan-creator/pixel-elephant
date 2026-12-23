"""The books he can have, and what he thinks of them. Add your own!

Every one is a real book that you can read for free. "number" is its number at
Project Gutenberg, a library of books that are old enough to belong to everybody.

He never tells you how a book ends.
"""

import book_art as art

BOOKS = {
    "white nights": {
        "name": "White Nights",
        "by": "Fyodor Dostoevsky",
        "price": 8,
        "picture": art.NIGHT,
        "number": 36034,
        "words": "The short one. A dreamer, a stranger, and four nights. My old copy "
        "got wet. I'm not saying what with.",
        "thoughts": [
            "He's friends with houses. One of them gets painted yellow, and he takes "
            "it personally. I like him.",
            "He's told her everything about himself. It took a whole night. She only "
            "asked who he was.",
            "I've finished. I'm fine. I went and stood next to a house for a while.",
        ],
        "question": "Was he lucky to have those nights, or would he be better off "
        "without them?",
    },
    "underground": {
        "name": "Notes from the Underground",
        "by": "Fyodor Dostoevsky",
        "price": 12,
        "picture": art.CELLAR,
        "number": 600,
        "words": "A man explains what's wrong with everybody, from a room he won't "
        "leave. The internet has caught up with him since.",
        "thoughts": [
            "He starts with \"I am a sick man.\" No hello. I've been to parties like "
            "that.",
            "He's been angry with an officer for years. The officer has no idea. He's "
            "bought new gloves for the revenge.",
            "I argued with him the whole way. He'd already thought of everything I "
            "said, and it hadn't helped him at all.",
        ],
        "question": "He can see exactly what he's doing wrong. Why isn't that enough?",
    },
    "karamazov": {
        "name": "The Brothers Karamazov",
        "by": "Fyodor Dostoevsky",
        "price": 30,
        "picture": art.BROTHERS,
        "number": 28054,
        "words": "The big one. A dreadful father, his sons, and a crime. It's also "
        "useful for reaching high shelves.",
        "thoughts": [
            "Everybody in this family is shouting, and they've only just sat down. "
            "I've drawn a map of who's cross with who.",
            "There's a story in it about an onion. It's one page long. I haven't "
            "looked at an onion the same way since.",
            "I've finished. I'd like to ring all of them up. I miss them, and I "
            "wouldn't have them in the house.",
        ],
        "question": "Which brother are you on a good day? And on a bad one?",
    },
    "time machine": {
        "name": "The Time Machine",
        "by": "H. G. Wells",
        "price": 10,
        "picture": art.CLOCK,
        "number": 35,
        "words": "A man goes to the year 802,701 and is still late for dinner. It's "
        "short. Time isn't.",
        "thoughts": [
            "He comes back with no shoes on, and what he wants is the mutton. That's "
            "how I know it's true.",
            "The year 802,701 looks lovely. I don't trust it. Nobody's asked where "
            "the lunch comes from.",
            "I've finished. I went outside and was very polite to the present.",
        ],
        "question": "If you had the machine for one afternoon, which way would you go?",
    },
    "moonstone": {
        "name": "The Moonstone",
        "by": "Wilkie Collins",
        "price": 14,
        "picture": art.DIAMOND,
        "number": 155,
        "words": "A diamond goes missing in the night, in a house full of people who "
        "were definitely asleep.",
        "thoughts": [
            "The butler asks Robinson Crusoe for advice. The book. He's worn out six "
            "copies. I trust him completely.",
            "Everybody takes a turn at telling it, and they're all very fair, except "
            "about each other.",
            "I've finished. I had a list of suspects. I'd like nobody to see the list.",
        ],
        "question": "Who did you suspect first? Be honest. I had the dog.",
    },
    "three men": {
        "name": "Three Men in a Boat",
        "by": "Jerome K. Jerome",
        "price": 10,
        "picture": art.BOAT,
        "number": 308,
        "words": "Three men go on a boat for their health. Nothing happens. It's the "
        "funniest nothing I've ever read.",
        "thoughts": [
            "He reads a medical book and finds out he has every illness in it, except "
            "housemaid's knee. He's a bit hurt about the knee.",
            "The dog's called Montmorency. He's the only one with a plan.",
            "I've finished. I laughed so much that a neighbour knocked. I read him "
            "some of it. He's still here.",
        ],
        "question": "Which one would you leave on the river bank?",
    },
    "metamorphosis": {
        "name": "Metamorphosis",
        "by": "Franz Kafka",
        "price": 10,
        "picture": art.BEETLE,
        "number": 5200,
        "words": "A man wakes up as an enormous insect and worries about being late "
        "for work. You'll know somebody like that.",
        "thoughts": [
            "He's got far too many legs, and he's thinking about the seven o'clock "
            "train. I've put the kettle on for him.",
            "I keep watching the family instead of him. I think that's the trick.",
            "I've finished. It's a small book. It's taken up the whole room.",
        ],
        "question": "Who changed the most in that flat?",
    },
    "meditations": {
        "name": "Meditations",
        "by": "Marcus Aurelius",
        "price": 12,
        "picture": art.COLUMN,
        "number": 2680,
        "words": "A Roman emperor's private notes to himself. He ran an empire, and "
        "he still had to talk himself out of bed.",
        "thoughts": [
            "It starts with him thanking people, one by one. It goes on for pages. I "
            "started my own list. You're on it.",
            "He finds getting up hard, too. He's an emperor. He has people for that, "
            "and they can't do it for him.",
            "I've finished, and I'm very calm. Somebody took my chair, and I let "
            "them. I've thought about it only nine times.",
        ],
        "question": "Which line would you stick on the fridge?",
    },
    "persuasion": {
        "name": "Persuasion",
        "by": "Jane Austen",
        "price": 14,
        "picture": art.LETTER,
        "number": 105,
        "words": "She let somebody talk her out of him, years ago. Now he's back, and "
        "everyone has to be polite about it.",
        "thoughts": [
            "Her father only ever reads one book. It's a list of important families, "
            "and he's in it.",
            "They're in the same room, and they're not saying it. I've shouted at the "
            "page twice.",
            "I've finished. There's a letter in it. That's all I'll say. I had to lie "
            "down on the rug.",
        ],
        "question": "When is it right to listen to good advice, and when isn't it?",
    },
    "holmes": {
        "name": "The Adventures of Sherlock Holmes",
        "by": "Arthur Conan Doyle",
        "price": 12,
        "picture": art.GLASS,
        "number": 1661,
        "words": "Twelve cases. One before bed is sensible. I've never met anyone who "
        "was sensible.",
        "thoughts": [
            "He knows how many steps go up to his own front room. It's seventeen. I "
            "went and counted mine. I live on the ground floor.",
            "A man gets paid to copy out an encyclopaedia, because of his red hair. "
            "I'd have asked one more question.",
            "I've finished. I looked at the postman and said \"I see you've come from "
            "outside.\" He was amazed.",
        ],
        "question": "Which case would you have solved before him?",
    },
    "frankenstein": {
        "name": "Frankenstein",
        "by": "Mary Shelley",
        "price": 14,
        "picture": art.STORM,
        "number": 84,
        "words": "He makes somebody, and then he won't look after him. People say it's "
        "about a monster. They don't say which one.",
        "thoughts": [
            "It starts with letters home from a ship in the ice. I checked the cover. "
            "It's the right book. Be patient.",
            "The creature teaches himself by listening through a wall. He's better "
            "read than me now. I'm trying to be pleased for him.",
            "I've finished. Nobody asked him to sit down. Not once. I keep thinking "
            "about a chair.",
        ],
        "question": "Whose side were you on, and did it change?",
    },
    "flatland": {
        "name": "Flatland",
        "by": "Edwin A. Abbott",
        "price": 12,
        "picture": art.SHAPES,
        "number": 201,
        "words": "It's told by a square. A real one. He lives in a world with no up, "
        "and he's sure that's all there is.",
        "thoughts": [
            "The more sides you have, the more important you are. They're very proud "
            "of it. From here they're all just flat.",
            "Everyone in it looks like a line to everyone else. Imagine picking your "
            "friends up from the station.",
            "I've finished. I've been looking for a direction I can't point at. I've "
            "walked into a door.",
        ],
        "question": "What's the thing we're all too flat to see?",
    },
    "enchanted april": {
        "name": "The Enchanted April",
        "by": "Elizabeth von Arnim",
        "price": 12,
        "picture": art.FLOWERS,
        "number": 16389,
        "words": "Four women who barely know each other rent a small castle in Italy "
        "for a month. It's for when it won't stop raining.",
        "thoughts": [
            "It starts with an advert in a newspaper. I read all the adverts now. "
            "I've nearly bought a wardrobe.",
            "Four strangers and one castle. Someone's already taken the good room. I "
            "know exactly who I'd be, and I'm not proud.",
            "I've finished. I've opened all my windows. It's freezing. I'm calling it "
            "Italy.",
        ],
        "question": "Who would be the other three in your castle?",
    },
}
