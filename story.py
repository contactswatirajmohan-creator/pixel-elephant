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
    """Add the next page of this kind. False if there are none left yet.

    A chapter opens with its first scene. If you run out of clues or letters
    before that, you get a scene instead, so nothing you do is wasted.
    """
    open_chapters = {PAGES[name]["chapter"] for name in notes["found"]} | {1}
    for wanted in (kind, "scene"):
        for name, page in PAGES.items():
            is_open = wanted == "scene" or page["chapter"] in open_chapters
            if page["kind"] == wanted and is_open and name not in notes["found"]:
                notes["found"].append(name)
                return True
    return False


def book(kind, *chapters):
    """Give every page a name, such as "scene 1", and its chapter's number."""
    pages = {}
    for chapter, texts in enumerate(chapters, start=1):
        for title, text in texts:
            name = f"{kind} {len(pages) + 1}"
            page = {"kind": kind, "chapter": chapter, "title": title, "text": text}
            pages[name] = page
    return pages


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

# --- Chapter two ---

MORE_SCENES = [
    (
        "A short list",
        "I've made a list of everybody who might want to hide a day from me. It's a "
        "short list. I'm on it.\n\n\"Why would you hide a person you liked?\" said "
        "Madame Ink. She'd put her hat back on. We've agreed not to discuss the "
        "hat.\n\n\"So that nobody could take her,\" I said.\n\nI said it straight "
        "away. It didn't feel like an idea. It felt like something I'd been told "
        "once, in a hurry, by me.",
    ),
    (
        "The Library of Unfinished Things",
        "If you stop halfway, it ends up here. Novels. Scarves. One very long "
        "argument about a fence.\n\nThe books move about at night, and they sulk if "
        "you skip a page. The librarian is a heron. We know each other socially. We "
        "both pretended that we didn't.\n\n\"I'm looking for something I started,\" "
        "I said.\n\n\"Everyone is,\" said the heron, and gave me a very small lamp.",
    ),
    (
        "Mid-sentence",
        "It was on the bottom shelf, sulking. A thin grey book with my handwriting "
        "on the front: IN CASE I GO LOOKING.\n\nOnly one page had been filled "
        "in.\n\n\"Dear me,\" it said. \"Don't. I know that you want to. You'll be "
        "very clever about it, and you'll bring friends. But he can't find her by "
        "himself. He can only find her if you\"\n\nAnd that was all. I turned it "
        "over. I shook it. I've never been so annoyed with an author.",
    ),
    (
        "Platform seven, again",
        "There is a platform seven. It's at the bottom of the sea.\n\nTrains still "
        "come in, very slowly, with their lamps lit. The doors open. Nobody gets "
        "off. The doors close, and somebody announces a delay.\n\nMadame Ink grew "
        "up around here. A lobster in a ticket collector's cap looked at her and "
        "said, \"Oh, so you've come back, then,\" and she paid for all of us and "
        "wouldn't say a word.\n\nEverybody has a station like that.",
    ),
    (
        "Lost property",
        "Behind the ticket office there's a room full of days that nobody asked "
        "for.\n\nThey're on shelves, with labels. A SUNDAY, HARDLY USED. AN "
        "EVENING, SCROLLED. I found a whole February. Each one hummed a little when "
        "I walked past, like a fridge that hopes you'll open it.\n\nThere was a "
        "space on the last shelf. The label said: TUESDAY. NOT YET RECEIVED.\n\nI "
        "read it three times. He doesn't have her. He has never had her. He's still "
        "waiting.",
    ),
    (
        "The Night Market of Elsewhere",
        "It's open whenever you should be asleep. A jellyfish sold me a lantern "
        "that was also her cousin. A wizard was selling left shoes. He said that "
        "the right ones were a different department.\n\nAnd at the end of the row "
        "was a plain, tidy stall. SPARE HOURS, it said. GENTLY TAKEN.\n\nZib asked "
        "what an afternoon costs.\n\n\"Nothing,\" said the pleasant man. \"You only "
        "have to not be using it.\"\n\nHe was nice about it. That's what I'd like "
        "people to understand. He was so nice.",
    ),
    (
        "My five minutes",
        "They were on his stall, in a jar. FIVE MINUTES, ELEPHANT, ONE BENCH.\n\nI "
        "bought them back. It cost me a pen that I'd been hoping someone would "
        "return.\n\nWhen I took the lid off, I was on the bench again, and it was "
        "snowing, and he was asking me something. \"Where did you put her?\" he "
        "said.\n\n\"I don't remember,\" I said.\n\nAnd he smiled, and patted my "
        "knee, and said, \"No. But you're going to.\"",
    ),
    (
        "Ignat confesses",
        "We climbed all nine flights. Ignat was at his desk, confessing to a pot "
        "plant.\n\n\"I stamped it,\" he said, when he saw us. \"The form. The "
        "violet one.\"\n\nHe'd told me on the first night. He'd told me on the "
        "stairs. He's told everybody, for weeks, between the harvest and the broken "
        "window, and not one of us wrote it down.\n\nThe form said: REQUEST TO "
        "MISLAY ONE DAY. Applicant: an elephant. Remarks: very polite, crying a bit.",
    ),
    (
        "The bill",
        "It came by post, a day late. From B. Thrice, Wizard.\n\nOne lock, large. "
        "One key that nobody would notice. One forgetting, elephant size. \"That "
        "last one's extra,\" he'd written. \"There is so much of you to get "
        "round.\"\n\nPAID IN FULL, it said. In my handwriting.\n\nHe wouldn't look "
        "at me. \"You asked me not to tell you,\" he said. \"I've had to be rude to "
        "you for weeks. I'm not even good at it.\"",
    ),
    (
        "Page thirty-one",
        "Zib put the forty pages on my lap and went to stand by the window.\n\nI "
        "won't tell you all of it. Page thirty-one is the end of the day. The rain, "
        "the square, the scarf. She says, \"Will you remember me?\" I say, \"Not if "
        "this works.\"\n\nAnd she says, \"Well. No worries if not.\"\n\n\"I have "
        "studied small talk on six planets,\" said Zib, to the window. \"That is "
        "the saddest sentence I ever wrote down. I say it to everybody. I thought "
        "someone should.\"",
    ),
    (
        "The eighth arm",
        "I asked Madame Ink about the arm. The one that's always wrong, and always "
        "points at me.\n\n\"It is not pointing at you,\" she said slowly. She'd "
        "gone a colour I hadn't seen before. \"I think that I owe it an "
        "apology.\"\n\nI turned round.\n\nThe library, behind the lamp. The "
        "station, on the bench. The stairs, two floors down. He'd held a door for "
        "me once. I said thank you.\n\nHe can only find her if I show him the way. "
        "And I have been so thorough.",
    ),
    (
        "The door",
        "He was at the Hotel Pell before us, holding the forty-first key.\n\n\"I'd "
        "never have managed it alone,\" said the pleasant man, and he opened the "
        "door.\n\nRain blew out all over the carpet. Mrs Pell went to fetch towels. "
        "And the room was empty.\n\nThe window was open. From the sill a wire went "
        "up, over the sea, over the clouds, to the Moon, where somebody had left a "
        "light on.\n\nHe'd stopped smiling. I looked at his face, and for once I "
        "could have described it. He was worried.\n\nEND OF CHAPTER TWO",
    ),
]

MORE_CLUES = [
    (
        "A library card",
        "It fell out of my hat. It's in my name, and it's been stamped eleven "
        "times. I've never been to a library. I'd have told you. I'd have told "
        "everyone.",
    ),
    (
        "Rumour: the heron knows",
        "The librarian is a heron. The heron in my pottery class is a heron. They "
        "say that they've never met. They said it at the same time.",
    ),
    (
        "A wet footprint",
        "One footprint on the ninth floor, round, about my size. It's going the "
        "other way. I put my foot in it. It fits. I don't care for that at all.",
    ),
    (
        "The delay",
        "\"We are sorry for the delay to the Tuesday service.\" That's what the "
        "voice at the station says. I've listened to it forty times. It does sound "
        "sorry.",
    ),
    (
        "Rumour: the Moon, continued",
        "The light on the far side goes off at eleven and comes on again at six. So "
        "whoever it is, they're sensible. That rules out most of the people I know.",
    ),
    (
        "A price list",
        "ONE HOUR, WAITING FOR A REPLY. ONE MORNING, MEANING TO START. The dearest "
        "thing on the list is A DAY SOMEBODY LOVED. It says: PRICE ON REQUEST. It's "
        "been underlined.",
    ),
    (
        "Rumour: he was a clerk",
        "Somebody at the Bureau remembers a very pleasant colleague. He had the "
        "desk by the window. He asked for five minutes off. That was a long time "
        "ago, and he never came back for his mug.",
    ),
    (
        "The mug",
        "I found the mug. It says WORLD'S. That's all. The rest has worn off. I "
        "felt sorry for him for about a second, and I've decided not to look into "
        "it.",
    ),
    (
        "The other side of the scarf",
        "There's a label inside my scarf, sewn in with violet thread. HAND WASH "
        "ONLY. And under that, much smaller: AND LOOK UP.",
    ),
    (
        "Rumour: there are more",
        "Captain Zuri's sack is getting heavier. If every letter is for somebody "
        "inside a lost day, then it isn't one day. It's a whole town of them. She "
        "has started running at night.",
    ),
    (
        "The Thursday Lobby replies",
        "A letter from Thursday's solicitors. The coat was a birthday present. "
        "They've enclosed the receipt. I've written back to say sorry, and that "
        "it's a very good coat.",
    ),
    (
        "A knot",
        "There's a hook on the sill of Mrs Pell's back window, and a knot on the "
        "hook. It's a wire walker's knot. You tie it from the inside, when you're "
        "leaving.",
    ),
]

MORE_LETTERS = [
    (
        "The soup place",
        "Dear you,\n\nI found the place where you had the soup. The bowl is still "
        "warm. Everything here is still about to happen.\n\nI've sat in your chair. "
        "It's a bit dramatic, having a chair. But there's nobody to see, and you "
        "were right about the soup.\n\nYou didn't say why I had to stay. You only "
        "said that you were sorry, a lot, and very fast.\n\nYours, as of last "
        "Tuesday,\nOdette",
    ),
    (
        "Things I can do",
        "Dear you,\n\nI've made a list of things I can do from here. Wait. Worry. "
        "Learn to whistle.\n\nI've done the first two. I was good at them. I'd like "
        "it known that I was excellent.\n\nToday I'm on the third. It's going "
        "badly, and I haven't been so happy in a week, or whatever this "
        "is.\n\nYours, as of last Tuesday,\nOdette",
    ),
    (
        "About the plan",
        "Dear you,\n\nI've thought about your plan. You hid me so that nobody could "
        "take me. It was kind. It was also, if you don't mind, a cupboard.\n\nNext "
        "time, ask me. I might have had a better one. I walk on wires for a living. "
        "I'm not a teapot.\n\nI'm not cross. I'm a little cross.\n\nYours, as of "
        "last Tuesday,\nOdette",
    ),
    (
        "One step long",
        "Dear you,\n\nThe rain has a top. Did you know? I've been up to look. Above "
        "it, it's just night, and very quiet, and there's something shining to tie "
        "a wire to.\n\nIf you get this, don't use the door. He'll be behind you. "
        "He's always behind somebody.\n\nI'm not waiting any more. I'm walking. "
        "It's different. You'll like it.\n\nLook up.\n\nYours, for now,\nOdette",
    ),
]

PAGES = {
    **book("scene", SCENES, MORE_SCENES),
    **book("clue", CLUES, MORE_CLUES),
    **book("letter", LETTERS, MORE_LETTERS),
}
