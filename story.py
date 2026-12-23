"""Pookie pie and the Missing Tuesday. SPOILERS: every page is in here.

The rules are at the top and the pages are below. You find a page by finishing
a step, ticking habits or reaching a goal. A page you have found stays found.
"""

import diary
import habits
import safe_file

FILE = diary.FOLDER / "story.json"
TICKS_FOR_A_CLUE = 3


def read():
    notes = safe_file.read(FILE)
    ticks = notes.get("ticks")
    return {
        "found": [n for n in safe_file.list_in(notes, "found") if n in PAGES],
        "paid": safe_file.list_in(notes, "paid"),
        "ticks": ticks if isinstance(ticks, int) else 0,
    }


def begin():
    """Open the book at page one. Returns True only the first time."""
    notes = read()
    if notes["found"]:
        return False
    find_next(notes, "scene")
    safe_file.write(FILE, notes)
    return True


def pages():
    """The pages you have found, in the order you found them."""
    return [PAGES[name] for name in read()["found"]]


def for_step(tag):
    return pay(tag, "scene")


def for_goal(tag):
    return pay(tag, "letter")


def for_habit(habit):
    """Every third tick turns up a clue."""
    tag = f"{habits.today()} {habit}"
    notes = read()
    if tag in notes["paid"]:
        return False
    notes["paid"].append(tag)
    notes["ticks"] += 1
    found = notes["ticks"] % TICKS_FOR_A_CLUE == 0 and find_next(notes, "clue")
    safe_file.write(FILE, notes)
    return found


def pay(tag, kind):
    """Swap something you did for a page. Each thing you do counts only once."""
    notes = read()
    if tag in notes["paid"]:
        return False
    notes["paid"].append(tag)
    found = find_next(notes, kind)
    safe_file.write(FILE, notes)
    return found


def find_next(notes, kind):
    """Add the next page of this kind. False if there are none left yet."""
    for name, page in PAGES.items():
        if page["kind"] == kind and name not in notes["found"]:
            notes["found"].append(name)
            return True
    return False


def book(kind, pages):
    """Give every page a name, such as "scene 1"."""
    return {
        f"{kind} {number}": {"kind": kind, "title": title, "text": text}
        for number, (title, text) in enumerate(pages, start=1)
    }


# --- The pages ---

SCENES = [
    (
        "The rain was real",
        "I want to start there, because people have been difficult about it.\n\n"
        "It was a Tuesday. I had soup. On the high wire above the square, an "
        "elephant in a grey coat was walking home, as if that were a normal way to "
        "walk home. She said, \"You'll catch cold,\" and dropped me her scarf.\n\n"
        "In the morning it was Wednesday, and there was no wire. The baker says "
        "yesterday was Monday. I'm not upset. I'd just like it noted that I'm "
        "wearing the scarf.",
    ),
    (
        "Platform seven",
        "There was a ticket folded inside the scarf. Monday to Wednesday, calling "
        "at one place in between. Somebody has scratched out the name.\n\n"
        "I took it to the station. The clerk held the ticket up to the light. Then "
        "she held me up to the light, which I thought was a lot.\n\n"
        "\"We don't have a platform seven,\" she said.\n\n"
        "I hadn't mentioned a platform.",
    ),
    (
        "Nine flights",
        "Lost days are handled by the Bureau of Days. Nine flights of stairs. "
        "No lift. There's a suggestion box about the lift. It's on the ninth floor.\n\n"
        "The night clerk is a bear called Ignat. I said, \"I've come about a "
        "Tuesday,\" and he put down his pen and wept.\n\n"
        "\"It was me,\" he said. \"The window. The bad harvest. Your knee.\"\n\n"
        "There's nothing wrong with my knee. He looked so disappointed that I limped "
        "on the way out.",
    ),
    (
        "The warm drawer",
        "The Bureau files every day that has ever happened. The cabinets are cold, "
        "because the past is.\n\n"
        "One drawer was warm.\n\n"
        "It was labelled MISCELLANEOUS, in very careful handwriting. I put my ear "
        "to it. I have a lot of ear. Inside, quite clearly, it was raining.\n\n"
        "Ignat said that he had no key. He said it four times. I'd asked once.",
    ),
    (
        "Eight theories",
        "I've hired a detective. Madame Ink lives in a bathtub on the harbour "
        "front and doesn't take off her hat.\n\n"
        "\"You had soup,\" she said, before I'd sat down. \"You climbed stairs. You "
        "are in love. Your left pocket is a disgrace.\"\n\n"
        "She works on eight theories at once, one for each arm. \"Seven of my arms "
        "are brilliant,\" she told me. \"One is always wrong.\"\n\n"
        "I asked which one. All eight pointed at each other.",
    ),
    (
        "A spell, slightly late",
        "Arm number three led us to a wizard. Bartholomew Thrice has been expelled "
        "three times, always from the same school. He keeps the letters framed.\n\n"
        "His spells work. They just arrive a day late. He asked for tea on Sunday, "
        "and it hit him on Monday.\n\n"
        "\"And what did you cast last Monday?\" said Madame Ink.\n\n"
        "He went the colour of milk. \"It was only a small one,\" he said. \"I never "
        "heard it land.\"",
    ),
    (
        "No worries if not",
        "Zib is an auditor from a planet with nineteen moons. Zib is here to study "
        "small talk, and has a clipboard.\n\n"
        "Every night Zib files a report. Monday's report: one page. Wednesday's "
        "report: one page. In between was a report of forty pages, tied with "
        "violet ribbon.\n\n"
        "\"That is a printing error,\" said Zib.\n\n"
        "\"Can I read it?\"\n\n"
        "Zib thought for a long time. \"No,\" said Zib. \"But no worries if not.\"",
    ),
    (
        "Post for nobody",
        "Captain Zuri delivers the mail so fast that some of it hasn't been written "
        "yet. She's a cheetah. She will tell you that she's a cheetah.\n\n"
        "She's had a sack of letters for weeks, for people who aren't in any "
        "street, any book or anybody's memory. She has kept every one dry.\n\n"
        "\"I don't return post,\" she said. \"Somebody is waiting for these.\"\n\n"
        "Then she gave me one. It was for me. Violet ink. The stamp was still wet, "
        "and it smelled of rain.",
    ),
    (
        "Five more minutes",
        "I met a very nice man on the bench outside the Bureau. We got on. He asked "
        "if I could spare five minutes, and I said of course.\n\n"
        "When I stood up, it was dark, and there was snow on my hat.\n\n"
        "I told Madame Ink. \"Describe him,\" she said. I opened my mouth. I'm an "
        "elephant. I remember every face I have ever seen.\n\n"
        "\"He was pleasant,\" I said.\n\n"
        "She stopped writing with all eight arms.",
    ),
    (
        "Forty rooms, forty-one keys",
        "The Hotel Pell is by the sea. Mrs Pell met us at the door. She has been "
        "dead for some time, but she thinks it's everybody else, and is very kind "
        "about it.\n\n"
        "\"You poor things,\" she said. \"You must be freezing.\"\n\n"
        "Forty rooms. I counted the keys behind her desk. Forty-one. The last one "
        "was swinging, very slightly, as if somebody had just hung it up.\n\n"
        "\"Oh, that room,\" said Mrs Pell. \"It's only there on some days.\"",
    ),
    (
        "The guest book",
        "Madame Ink turned the pages of the guest book. Monday, eleven guests. "
        "Wednesday, nine. And between them, a page that had been glued shut.\n\n"
        "She has a way with glue. She has a way with most things.\n\n"
        "TUESDAY, it said. Room forty-one. One guest, checked in just after the "
        "rain began. Length of stay: until she is found.\n\n"
        "I know that handwriting. It leans to the left, and the T's are proud.\n\n"
        "It's mine.",
    ),
    (
        "What I don't remember",
        "So. I was here, on a day that never happened, and I signed for a room.\n\n"
        "I don't remember it. I want you to understand what it costs me to say "
        "that. I remember my first puddle.\n\n"
        "Madame Ink took off her hat, which I'd been told she never does.\n\n"
        "\"You haven't lost a day,\" she said gently. \"I think that you hid one.\"\n\n"
        "Behind the desk, the forty-first key had stopped swinging. It was gone.\n\n"
        "END OF CHAPTER ONE",
    ),
]

CLUES = [
    (
        "A puddle",
        "One puddle in the middle of the square. It hasn't rained since Monday. It "
        "won't dry. I've been checking. I have the time.",
    ),
    (
        "Rumour: the Thursday Lobby",
        "Ask yourself who gains. With no Tuesday, Thursday moves up a place. "
        "Thursday has a new coat. I'm not accusing anyone. I'm describing a coat.",
    ),
    (
        "A stamp in the wrong ink",
        "Every form at the Bureau is stamped in black. I found one in violet. It "
        "says APPROVED. It doesn't say what.",
    ),
    (
        "Rumour: the Moon",
        "The Moon is in on it. It has been turning, very slowly, to look. Compare it "
        "with last week. I'll wait.",
    ),
    (
        "The baker's list",
        "The baker makes a special for each day of the week. There are seven hooks "
        "on his wall and six signs. He's hung an oven glove on the spare hook. He "
        "doesn't know why he bought the hook.",
    ),
    (
        "Overheard on the stairs",
        "\"He asked for Tuesday by name,\" somebody said, two floors up. \"Nobody "
        "asks for a Tuesday.\" Then a door closed, softly, the way a door closes "
        "when it knows.",
    ),
    (
        "Rumour: it was Ignat",
        "Ignat did it, and has been telling everyone for years. The trouble with a "
        "bear who confesses to everything is that it's the perfect place to hide.",
    ),
    (
        "Two holes in the wall",
        "High on both sides of the square, there's a hole where a hook would go. "
        "The right height for a wire. The plaster around them is still fresh.",
    ),
    (
        "A free sample",
        "A tiny bottle on my doorstep. The label says: ONE SPARE AFTERNOON, WITH "
        "COMPLIMENTS. I haven't opened it. When I shake it, I can hear a television.",
    ),
    (
        "Rumour: there was never a Tuesday",
        "Someone has pinned a note to my door. \"There was never a Tuesday. She's a "
        "trick to keep you looking.\" Very neat handwriting. Who is that neat when "
        "they're telling the truth?",
    ),
    (
        "The eighth arm",
        "I've been watching Madame Ink's arms. The one that is always wrong is the "
        "one that keeps pointing at me. I found that very comforting until today.",
    ),
    (
        "Rumour: the elephant",
        "The last rumour is about me. It says I gave Tuesday away myself, and it's "
        "the one thing I've ever forgotten. I've put it at the bottom of the wall, "
        "behind the plant.",
    ),
]

LETTERS = [
    (
        "Violet ink",
        "Dear you,\n\nIt is still raining here. I've counted the windows on the "
        "square, and then counted them again to be polite.\n\nIs the scarf warm "
        "enough? I pretended I had another one.\n\nYou looked up. Do you know how "
        "rarely people look up?\n\nYours, as of last Tuesday,\nOdette",
    ),
    (
        "The trick to a wire",
        "Dear you,\n\nPeople think the trick is balance. It isn't. The trick is to "
        "decide where you're going, and then take only the next step. The wire is "
        "always exactly one step long.\n\nSome of the windows have gone dark. I'm "
        "sure it's nothing.\n\nYours, as of last Tuesday,\nOdette",
    ),
    (
        "A man on a bench",
        "Dear you,\n\nA very pleasant man has asked me for five minutes. I told him "
        "that I was busy waiting. He said that he'd wait with me.\n\nHe doesn't get "
        "wet. I thought you should know that.\n\nDo hurry, but don't run. The "
        "stairs are slippery.\n\nYours, as of last Tuesday,\nOdette",
    ),
    (
        "Room forty-one",
        "Dear you,\n\nI've found a door in the rain with a number on it. Your name "
        "is on the other side, in your own handwriting.\n\nYou never told me that "
        "you had been here before.\n\nI'm not angry. I'm only going to sit down for "
        "a moment.\n\nYours, as of last Tuesday,\nOdette",
    ),
]

PAGES = {**book("scene", SCENES), **book("clue", CLUES), **book("letter", LETTERS)}
