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

# --- Chapter three ---

FAR_SCENES = [
    (
        "The next step",
        "I'd like to talk about the wire. It was as thick as my thumb, and I haven't "
        "got a thumb.\n\n"
        "The pleasant man put one foot on it. His foot went through, like a foot "
        "through a puddle. \"It only holds people who are going somewhere,\" he "
        "said. He said it lightly. He'd clearly tried it before.\n\n"
        "She told me the trick once. Decide where you're going, and then take only "
        "the next step.\n\n"
        "So I took it. The wire made a rude noise, and held.",
    ),
    (
        "On your left",
        "Madame Ink came too. She has eight arms, so for her a wire is mostly a "
        "banister.\n\n"
        "Above the clouds, somebody said, \"On your left,\" and Captain Zuri went "
        "past us, running. Then she came back, which she never does.\n\n"
        "\"Post,\" she said. It was for me. It was from me. The handwriting was "
        "terrible, as if I'd been standing on something.\n\n"
        "\"I haven't written this,\" I said.\n\n"
        "\"No,\" said Zuri. \"Open it when you're stuck.\" And she was a dot.",
    ),
    (
        "Mind the rug",
        "The far side of the Moon has a lamp, a kettle, one chair, and a window "
        "that faces us. We knocked, although there wasn't a door.\n\n"
        "\"Mind the rug,\" said the Moon.\n\n"
        "It's shy. It has kept one side to itself for as long as anyone can "
        "remember, and people have been quite personal about it.\n\n"
        "\"You're the elephant,\" it said. \"I've been turning round to get a "
        "better look at you. It's murder on my neck.\"",
    ),
    (
        "Two cups",
        "There were two cups by the kettle. One was still warm.\n\n"
        "\"You've just missed her,\" said the Moon. \"Grey coat. Lovely manners. She "
        "was learning to whistle. I didn't like to say anything.\"\n\n"
        "I asked how long ago she'd left.\n\n"
        "\"What day is it down there?\"\n\n"
        "\"Wednesday,\" I said.\n\n"
        "\"Then it was yesterday,\" said the Moon. And I had to sit down in the "
        "chair, because it's the first time that anybody has agreed with me.",
    ),
    (
        "What you can see from here",
        "From the Moon's window, you can see all the days there have ever been. "
        "They look like a town at night. Most of the windows are lit. Those are the "
        "ones that somebody remembers.\n\n"
        "Then there are the dark ones. I'd expected a few. It was whole streets.\n\n"
        "\"Your friend asked me who lives there,\" said the Moon. \"I said nobody. "
        "She said, 'Have you knocked?'\"\n\n"
        "So that's where she went. She'd been rescued for about an hour, and she'd "
        "gone to get the others.",
    ),
    (
        "In a certain light",
        "Ignat arrived. He'd climbed nine flights and then a wire, and he'd "
        "confessed the whole way up. There are clouds that know things now.\n\n"
        "He'd brought the pleasant man's mug. WORLD'S, it says, and then nothing.\n\n"
        "\"Hold it up,\" said the Moon.\n\n"
        "It turns out that some things only show in moonlight. The rest of the words "
        "came up slowly, like somebody walking towards you.\n\n"
        "WORLD'S MOST PUNCTUAL MAN.",
    ),
    (
        "The desk by the window",
        "\"His name was Mr Lull,\" said Ignat. \"He had the next desk. Never late. "
        "One day somebody was waiting for him at the station, and he said, 'I'll "
        "just take five more minutes, to finish this.'\n\n"
        "\"Then he took five more. I watched him. It got dark. I thought, someone "
        "should say something.\"\n\n"
        "He looked at his paws. He wasn't crying. That was how I knew.\n\n"
        "\"Nobody stole that day,\" he said. \"He spent it, and I was sitting right "
        "there. That's the one I did.\"",
    ),
    (
        "Stuck",
        "Past the Moon, the wire goes down the dark side of everything. No stars. "
        "After a while, there wasn't any wire either. It just stopped, neatly, in a "
        "knot.\n\n"
        "I stood there for some time. Then I remembered the letter.\n\n"
        "\"Dear me,\" it said. \"You're on the last bit, and you can't see a thing. I "
        "know. My knees were shaking when I wrote this. She can't see you either. "
        "But she's been practising.\"\n\n"
        "And underneath: \"WHISTLE, YOU GREAT LUMP.\"",
    ),
    (
        "Badly, from the left",
        "I whistled. I've got two metres of trunk. It sounded like a ferry.\n\n"
        "Nothing. Then somebody whistled back, very badly, from the left.\n\n"
        "She was sitting on the end of the other half of the wire, with her feet "
        "hanging down, as if it were a garden wall. Grey coat. No scarf.\n\n"
        "\"You're late,\" said Odette.\n\n"
        "\"I'm an elephant on a wire,\" I said.\n\n"
        "She looked at me for a while. \"You'll catch cold,\" she said, and moved up "
        "to make room.",
    ),
    (
        "I asked her this time",
        "I'd prepared a speech. It had three parts. What I said was, \"I'm sorry "
        "about the cupboard.\"\n\n"
        "\"It was a nice cupboard,\" said Odette. \"It had soup.\"\n\n"
        "I offered her the scarf. She said it had always been a bit much for her.\n\n"
        "Then I asked her what she wanted to do. It's a short question. I'd stolen "
        "a whole day because I hadn't asked it.\n\n"
        "\"Come and meet everybody,\" she said, and tied the two ends of the wire "
        "together. Mine's the ugly knot.",
    ),
    (
        "First class",
        "It's a town. It has streets, and a bakery, and one very old argument about "
        "a fence. Everyone in it is from a day that nobody remembers. They'd left a "
        "space on the board for the date.\n\n"
        "Captain Zuri brought the sack. She could have done the whole town in four "
        "seconds. She walked. She knocked on every door, and she waited, and she "
        "said each name out loud.\n\n"
        "It took all night. I've never seen her so slow, or so out of breath.",
    ),
    (
        "Five minutes late",
        "At the end of the town there's a platform. Seven. A woman was sitting on "
        "it with two tickets and a cake box.\n\n"
        "\"I'm waiting for Mr Lull,\" she said. \"He's only five minutes late. It's "
        "not like him.\"\n\n"
        "The clock over her head had been five minutes past for thirty years.\n\n"
        "He hadn't been hunting Odette. He'd been looking for the way in. And the "
        "train to here only runs on one thing: a day that somebody loved.\n\n"
        "I've got one of those. I've only got one.\n\n"
        "END OF CHAPTER THREE",
    ),
]

FAR_CLUES = [
    (
        "Mrs Pell's towels",
        "It rained out of room forty-one for a day and a night. Mrs Pell has hung "
        "the towels up to dry. They won't. She says that it's lovely to have "
        "something from abroad.",
    ),
    (
        "The Moon's handwriting",
        "There's a postcard on my mat. No stamp. It says: IT WASN'T ME. I ONLY "
        "WATCHED. SORRY ABOUT THE TIDES. The writing is very round.",
    ),
    (
        "Rumour: he can be late",
        "The pleasant man was seen running for a bus. He missed it. People say that "
        "he laughed, and then stood at the stop for an hour after the last one had "
        "gone.",
    ),
    (
        "A spell, arriving",
        "A cushion fell out of the sky and landed under me, about a second before I "
        "slipped. There was a note pinned to it. \"Cast this yesterday. Had a "
        "feeling. B. Thrice.\"",
    ),
    (
        "Zib's new form",
        "Zib has a form for goodbyes. It has one question on it. \"Did you say the "
        "thing?\" There's a box for yes, and a much bigger box for no.",
    ),
    (
        "The jar with no label",
        "Somebody bought every jar on the pleasant man's stall, and gave them all "
        "back to the people on the labels. It was the pleasant man. He won't say why. "
        "He's kept one back. It's empty.",
    ),
    (
        "Rumour: a cake",
        "The baker made a cake once, for a Tuesday, for two. Nobody came for the "
        "candles. He still has them in the drawer. He thinks that it might have been "
        "a birthday.",
    ),
    (
        "The arm, again",
        "Madame Ink has given her eighth arm a hat. It's very small. It has started "
        "pointing at the Moon, and nobody is laughing at it now.",
    ),
    (
        "Form 9, unfinished",
        "In the desk by the window there's a form, filled in beautifully, down to "
        "the last line. The last line says DATE. The pen is still lying next to it.",
    ),
    (
        "Rumour: the Thursday Lobby is sorry",
        "Thursday has offered to move back a place, if it would help. I didn't know "
        "what to say. I said that the coat still looks very good.",
    ),
    (
        "Lights",
        "I counted the lit windows on the square last night. There were eleven. "
        "Tonight there are twelve. Somebody has remembered something. It might have "
        "been you.",
    ),
    (
        "An announcement",
        "The voice at the station has changed what it says. \"The Tuesday service will "
        "leave as soon as it has a Tuesday. Thank you for waiting. Some of you have "
        "been marvellous.\"",
    ),
]

FAR_LETTERS = [
    (
        "From above the rain",
        "Dear you,\n\nI'm writing this on my knee, on a wire, so forgive the "
        "wobble.\n\nYou can see everything from up here. You can see how small the "
        "square is. I'd thought it was the whole world. I'd been so careful with "
        "it.\n\nI had a cup of tea with somebody very large and very shy. I'd tell "
        "you who, but you'd only say that you knew.\n\nYours, from above,\nOdette",
    ),
    (
        "Whistling, a report",
        "Dear you,\n\nI can do one note. It's not a good note. It sounds like a "
        "kettle that has had some news.\n\nBut it goes a long way in the dark, I've "
        "found. Further than a lamp does. If you were ever lost, you could walk "
        "towards it.\n\nI'm not saying that you're lost. I'm saying that I've got a "
        "note.\n\nYours, from the left,\nOdette",
    ),
    (
        "I knocked",
        "Dear you,\n\nThere are people in the dark windows. Nobody had ever knocked. "
        "A man opened the door and said, \"Is it morning?\" and I said that I'd go "
        "and see.\n\nI could have come straight back to you. I want you to know that "
        "I thought about it for a whole minute.\n\nBut I know what it's like in "
        "there. You'd have done the same. You'd have complained more.\n\nYours, and "
        "busy,\nOdette",
    ),
    (
        "To the Lost Property Office",
        "Dear Sir or Madam,\n\nI'd like to report a missing gentleman. Medium height. "
        "Kind eyes. A small ink stain on his right cuff, which he thinks I haven't "
        "noticed.\n\nHe's always on time, so I expect that it's the train.\n\nPlease "
        "tell him there's no hurry. I have a book, and the cake is keeping very "
        "well.\n\nYours faithfully,\nThe lady on platform seven",
    ),
]

PAGES = {
    **book("scene", SCENES, MORE_SCENES, FAR_SCENES),
    **book("clue", CLUES, MORE_CLUES, FAR_CLUES),
    **book("letter", LETTERS, MORE_LETTERS, FAR_LETTERS),
}
