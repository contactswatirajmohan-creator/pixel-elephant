"""A story for a story: what he tells you when you've finished a book. SPOILERS.

The first book gets the first one, and so on. They're short, and each one is
finished when it's finished.
"""

TALES = [
    {
        "title": "The shy lighthouse",
        "text": "There was a lighthouse that was shy. Every night it had to look at "
        "everybody, one at a time, and then look away.\n\n"
        "The ships didn't mind. They thought it was winking.\n\n"
        "One small boat always winked back. It had one lamp, and somebody's thumb. "
        "This went on for eleven years, and neither of them ever mentioned it.\n\n"
        "Then the boat got old, and was pulled up on the beach for good. It's a "
        "flower bed now. The lamp still works.\n\n"
        "The sailors complain that the light stays on that beach a little too long. "
        "It's never been fixed. Nobody wants to be the one who tells it.",
    },
    {
        "title": "The wizard's one spell",
        "text": "There was a wizard who only knew one spell. It made soup.\n\n"
        "The others could do weather. They were very nice about it, which was the "
        "worst part.\n\n"
        "Then a dragon came. The first wizard threw lightning, and the dragon "
        "enjoyed it. The second turned it into a larger dragon, by mistake. "
        "Everyone looked at the wizard with the soup.\n\n"
        "He put down a bowl. He'd never seen anyone so tired.\n\n"
        "\"Nobody's ever asked if I was hungry,\" said the dragon. \"They always "
        "start with the lightning.\"\n\n"
        "It comes on Thursdays now. He's learning a second spell. It's bread.",
    },
    {
        "title": "Room nine",
        "text": "In a hotel by the sea, room nine was haunted. The guests heard "
        "footsteps all night, and a sigh.\n\n"
        "A woman took it for a week, because it was cheap. On the first night she "
        "heard the steps. Up and down. Up and down. Then the sigh.\n\n"
        "\"What have you lost?\" she said.\n\n"
        "The footsteps stopped. It had been ninety years. People had screamed, and "
        "one had thrown a shoe. Nobody had ever asked.\n\n"
        "It was a button. They found it behind the skirting board, at four in the "
        "morning.\n\n"
        "The room costs the full price now. People say that it's lovely, but a bit "
        "quiet.",
    },
    {
        "title": "The map of small things",
        "text": "There was a woman who drew maps for a king. He wanted the mountains "
        "bigger. So she made them bigger. It was that sort of job.\n\n"
        "At night she drew another map, for herself. The wall where the cat sits. "
        "The corner that smells of bread. The step where her father used to wait.\n\n"
        "The king's map is in a museum. It got every mountain wrong, and it's been "
        "very useful to nobody.\n\n"
        "The other one was found in a drawer. The town's all different now. But a "
        "man took it out for a walk one day, and turned left where it said, and it "
        "still smells of bread.",
    },
    {
        "title": "The octopus who couldn't choose",
        "text": "An octopus went to a dance, and seven people asked her.\n\n"
        "She said yes to all of them. She had the arms for it, and one left over for "
        "a drink. It looked like the perfect evening.\n\n"
        "By nine o'clock she was in a knot. By ten, two of the partners were dancing "
        "with each other, and hadn't noticed. They're married now.\n\n"
        "She sat down by the wall and untied herself. It took an hour. Beside her was "
        "a crab, who had come alone, and was having a nice time sideways.\n\n"
        "\"Do you want to dance?\" he said. \"No,\" she said. He looked so relieved "
        "that she's been going to his house for lunch ever since.",
    },
    {
        "title": "The last train to Orlo",
        "text": "The last train to Orlo leaves at midnight. The guard counts the "
        "passengers when they get on, and again when they get off. There's always one "
        "more at the end.\n\n"
        "He told his boss. His boss told him to count better.\n\n"
        "So one night he looked at every face. A nurse. Two students. A man with a "
        "cello. At Orlo he looked again: a nurse, two students, a man with a cello. "
        "And himself, in the dark window, going home.\n\n"
        "He'd never counted himself before. Thirty years, and he'd never thought of "
        "it.\n\n"
        "He writes it down now. \"Four passengers, and me.\"",
    },
    {
        "title": "How to visit a planet",
        "text": "A visitor came from a planet where nobody sleeps. She was here for "
        "one week, to write a guide.\n\n"
        "\"Every night they all lie down, and stop,\" she wrote. \"They trust that "
        "they'll start again. They don't even discuss it.\"\n\n"
        "\"They leave their doors locked and their mouths open. If they love "
        "somebody, they stop next to them.\"\n\n"
        "On the last night she tried it herself. She lay in a field and closed all of "
        "her eyes. Something happened with a staircase and a goose.\n\n"
        "The guide has only one line now. \"Go,\" it says. \"Bring a blanket. I "
        "can't explain the goose.\"",
    },
    {
        "title": "The clockmaker's apology",
        "text": "A clockmaker had a quarrel with his brother, and they didn't speak "
        "for twenty years. He couldn't think how to begin.\n\n"
        "So he made a clock. He worked on it all winter, and sent it with no "
        "letter.\n\n"
        "It kept perfect time, except that once a day, at ten past four, it stopped "
        "for a moment. Then it carried on.\n\n"
        "His brother took it to be repaired. Three people looked at it, and nobody "
        "could find anything wrong.\n\n"
        "Then he remembered what had happened, that afternoon, at ten past four.\n\n"
        "He walked over. It was a long way. When the door opened he said, \"Your "
        "clock's slow,\" and they both laughed until they had to sit down.",
    },
    {
        "title": "The bear's good chair",
        "text": "A bear had a good chair, and nobody was allowed to sit in it.\n\n"
        "\"It's for guests,\" he told the guests. They sat on the floor.\n\n"
        "He dusted it on Mondays. Once a badger leaned on it, and had to be spoken "
        "to.\n\n"
        "Then one evening there was a storm, and a knock. It was a very old fox, wet "
        "through. She walked in, said good evening, and sat down in the good chair. "
        "She was asleep before he could say anything.\n\n"
        "He stood there for a while. Then he went to find a blanket.\n\n"
        "It creaks now, and there's fur on it. \"It's for guests,\" he says, and he "
        "pulls it out for you.",
    },
    {
        "title": "Case closed",
        "text": "The detective had never lost a case. This one was a cake.\n\n"
        "It had been on the table at noon. At one there were only crumbs. Five people "
        "were in the house, and every one of them said, \"It wasn't me.\"\n\n"
        "She measured the crumbs. She looked at a spoon for a long time. By six she "
        "had them all in the library.\n\n"
        "\"You each took one small piece,\" she said, \"and each of you thought that "
        "nobody would notice. You're all telling the truth. Nobody ate the cake.\"\n\n"
        "There was a silence. \"Then who took the last piece?\" said the cook.\n\n"
        "The detective put on her hat. \"Case closed,\" she said, rather quickly.",
    },
    {
        "title": "The whale and the postman",
        "text": "Whales sing the same song for a whole season, and then they change "
        "it. One of them always missed the change.\n\n"
        "He was still on last year's. The others thought it was sweet. He thought "
        "that everyone was out of tune.\n\n"
        "Far away, on an island, there was a postman who couldn't sleep. He'd put a "
        "microphone in the water, for company. In March, all the whales changed their "
        "song. One didn't.\n\n"
        "\"Good for you,\" said the postman.\n\n"
        "It was his wife's favourite, that song. It's an odd thing to say about a "
        "whale. But he sleeps now, from the second verse.",
    },
    {
        "title": "The end",
        "text": "There was a story that didn't want to finish. When the writer got "
        "near the last page, it brought in a cousin. Then a flood. Then a cousin who'd "
        "been in a flood.\n\n"
        "\"You have to stop,\" said the writer. \"People have got work in the "
        "morning.\"\n\n"
        "\"And then what happens to me?\" said the story.\n\n"
        "The writer thought about it. \"Somebody shuts the book,\" she said, \"and "
        "sits there, and doesn't turn off the light yet. That's you. That bit's the "
        "best part. You've never got to it.\"\n\n"
        "The story was quiet. Then it let the cousin go home.\n\n"
        "The end.\n\n"
        "Don't turn off the light yet.",
    },
]
