"""His own life. SPOILERS: every episode is in here.

He has a new one most days, whatever you ticked. He takes Sundays off. The
rules are at the top and the episodes are below.
"""

import random
from datetime import date

import diary
import habits
import safe_file

FILE = diary.FOLDER / "life.json"
SUNDAY = 6  # Python counts the days of the week from Monday, which is 0
RECENT = 4  # he only goes on about his last few episodes


def read():
    notes = safe_file.read(FILE)
    days = [day for day in safe_file.list_in(notes, "days") if isinstance(day, str)]
    seen = notes.get("seen")
    return {
        "days": days[: len(EPISODES)],  # the day each episode happened, in order
        "seen": seen if isinstance(seen, int) else 0,
        "announced": notes.get("announced"),
    }


def live():
    """Has anything happened to him today? It might be his day off."""
    notes = read()
    today = habits.today()
    if today in notes["days"] or len(notes["days"]) >= len(EPISODES):
        return
    is_day_off = date.fromisoformat(today).weekday() == SUNDAY
    if notes["days"] and is_day_off:
        return
    notes["days"].append(today)
    safe_file.write(FILE, notes)


def episodes():
    """Everything that has happened to him so far, oldest first."""
    days = read()["days"]
    return [{**episode, "day": day} for episode, day in zip(EPISODES, days)]


def has_news():
    notes = read()
    return len(notes["days"]) > notes["seen"]


def mark_as_seen():
    notes = read()
    notes["seen"] = len(notes["days"])
    safe_file.write(FILE, notes)


def should_tell():
    """He mentions a new episode once. After that, it waits for you."""
    notes = read()
    return has_news() and notes["announced"] != notes["days"][-1]


def mark_as_told():
    notes = read()
    notes["announced"] = notes["days"][-1]
    safe_file.write(FILE, notes)


def small_talk(last_time=None):
    """Something about his life, for no reason. Only things you've read about."""
    known = episodes()[: read()["seen"]][-RECENT:]
    lines = [e["later"] for e in known if e["later"] != last_time]
    return random.choice(lines) if lines else None


# "later" is what he might say about it over the next few days
EPISODES = [
    {
        "title": "A decision",
        "text": "I joined a pottery class. I'd walked past the poster four times, "
        "and the fourth time it felt personal.\n\n"
        "Everyone made a bowl. I made what the teacher called \"a decision\".\n\n"
        "There's a heron in the class. Very tall, very quiet, good coat. He looked "
        "at it for a long time, and then he asked to buy it.\n\n"
        "I said it wasn't for sale. Now I have to find out why I said that.",
        "later": "I've got clay behind one ear. It's a big ear. It could be spring.",
    },
    {
        "title": "The furniture",
        "text": "The snail upstairs is moving furniture again. One chair. He started "
        "on Thursday.\n\n"
        "It isn't loud. That's the trouble. It's one long, thoughtful scrape, and "
        "then nothing, and you lie there waiting for the rest of it.\n\n"
        "I went up to say something. He opened the door so slowly that by the time "
        "I saw his face, I'd forgiven him.\n\n"
        "He hadn't forgiven me. He says that I walk heavily.",
        "later": "Listen. Hear that? That's the chair. He's nearly at the rug.",
    },
    {
        "title": "The back row",
        "text": "Ignat from the Bureau got me into his choir. He's a bass. He cries on "
        "the low notes, and they're all low notes.\n\n"
        "The conductor asked me what I sing. I said that I wasn't sure. \"Just do "
        "what comes naturally,\" she said.\n\n"
        "They've replaced the window. Everyone was very nice about it.\n\n"
        "I'm in the back row now. The back row is in the garden.",
        "later": "I'm practising my part. It's eleven bars of silence. You'd be "
        "surprised how easy it is to get wrong.",
    },
    {
        "title": "How Sundays feel",
        "text": "The heron asked again. He didn't offer more money. He offered a "
        "reason.\n\n"
        "\"It looks like how Sundays feel,\" he said.\n\n"
        "Nobody has ever said that about something I made. People have said, \"Is it "
        "finished?\"\n\n"
        "I told him that I'd think about it. \"Good,\" he said. \"People don't, "
        "usually.\" Then he stood on one leg until the end of the class, and I "
        "couldn't tell if that was about me.",
        "later": "It looks like how Sundays feel. I keep checking. He's not wrong.",
    },
    {
        "title": "An easy pace",
        "text": "Captain Zuri asked if I'd like to go for a run. \"Easy pace,\" she "
        "said, and then she was a dot.\n\n"
        "Then she was behind me, which I still can't explain, with two coffees.\n\n"
        "This happened eleven times. She ran forty miles. I ran to the post box.\n\n"
        "She said that it was her best run all year. For once, there was somebody "
        "there when she got back.",
        "later": "My legs hurt. I ran to the post box. I'm telling everybody.",
    },
    {
        "title": "With conviction",
        "text": "There's a letter under my door, from upstairs. It took him three days "
        "to push it under. I watched it arrive.\n\n"
        "It says that I walk \"with a lot of conviction\". He's drawn a diagram. The "
        "diagram is very good, which makes it worse.\n\n"
        "My first answer was four pages. My second was one. My third one says, "
        "\"I'm sorry. What sort of chair is it?\"\n\n"
        "I've sent the third one. I'm going to regret this.",
        "later": "No answer from upstairs. It's only been a day. He'll have reached "
        "the envelope.",
    },
    {
        "title": "The kiln",
        "text": "The teacher opened the kiln, and everybody's bowls came out shining. "
        "My decision came out in two pieces.\n\n"
        "Nobody spoke. The heron took off his hat.\n\n"
        "I was all ready to be brave about it. Then I noticed that one half holds a "
        "spoon. Perfectly. As if it had been waiting for a spoon the whole time.\n\n"
        "So now I've made two things. I'm going to be unbearable.",
        "later": "I own a spoon rest. I made it by accident, which is the hard way.",
    },
    {
        "title": "What sort of chair",
        "text": "He answered. It's a rocking chair. It was his grandmother's. He's "
        "moving it to the window, because she liked to watch the street. He signed "
        "it \"Florian\".\n\n"
        "I read that twice. Then I sat down, which he probably heard.\n\n"
        "I offered to carry it. It would take me nine seconds. He thought about it "
        "overnight, and said no, thank you. He'd like it to take as long as it "
        "takes.\n\n"
        "I don't mind the scraping now. It's more like a clock.",
        "later": "Florian's resting. Big day tomorrow. That's the edge of the rug.",
    },
    {
        "title": "The only one looking up",
        "text": "The alto is ill, and she has the only solo. The conductor asked who "
        "would sing it. Everybody looked down at their shoes.\n\n"
        "I don't wear shoes.\n\n"
        "It's one note. I've got until Friday. I've sung it to the kettle, and to "
        "the wall. I sang it to Ignat, who wept, and confessed to something that "
        "happened in the spring.\n\n"
        "I think that means it's good.",
        "later": "I've got one note to sing. I've been going over it. It's been going "
        "over me.",
    },
    {
        "title": "Half each",
        "text": "I brought the heron the other half. I'd wrapped it in newspaper, so "
        "it would look like I hadn't thought about it.\n\n"
        "He said nothing for so long that I apologised, twice, for different "
        "things.\n\n"
        "Then he told me that he has a room by the river, with one window and "
        "nothing in it. \"I've been waiting for something to put there,\" he said.\n\n"
        "He's called Anselm. All this pottery, and I'd never asked.",
        "later": "Anselm. His name's Anselm. I'd been calling him \"you there\".",
    },
    {
        "title": "The note",
        "text": "I sang it.\n\n"
        "I came in early. Not by much. By about a verse. There was a silence, and "
        "in it there was only me, holding one note like somebody else's baby.\n\n"
        "Then Ignat came in underneath me. Also wrong. On purpose. Then the whole "
        "back row did. We carried on from there, and by the end it was a different "
        "song.\n\n"
        "Three people asked where they could buy it.",
        "later": "I came in a whole verse early, and I'd do it again. I probably will "
        "do it again.",
    },
    {
        "title": "Quite mild",
        "text": "Zib came to tea, for research. I poured. Zib wrote that down.\n\n"
        "\"When do you say the thing that you came to say?\" Zib asked.\n\n"
        "I explained that you don't. You talk about the weather, and you both "
        "know.\n\n"
        "Zib looked out of the window for a long time. \"It is quite mild,\" said "
        "Zib.\n\n"
        "\"I'm fond of you too,\" I said. Zib needed a new page.",
        "later": "It's quite mild today. I'm just saying. You know what I'm saying.",
    },
    {
        "title": "Four steps",
        "text": "The chair has reached the window. I heard it stop.\n\n"
        "I'd got used to it. I stood in my kitchen, and the quiet was enormous. "
        "Then there was a knock, or the beginning of one.\n\n"
        "Florian had come down to invite me up, to see the view. We left at once. "
        "We should be there by Wednesday.\n\n"
        "He's telling me about his grandmother. It's the best conversation I've had "
        "all year, and we've only done four steps.",
        "later": "We've reached the landing. I've brought sandwiches.",
    },
    {
        "title": "Behind a tree",
        "text": "I walked along the river to see Anselm's window. There it was, on the "
        "sill. Half of my decision, with the light coming in through the crack.\n\n"
        "Two strangers had stopped on the path. \"What is it?\" said one. \"I don't "
        "know,\" said the other. \"But I feel better.\"\n\n"
        "I didn't tell them. I was behind a tree. Quite a lot of me wasn't behind "
        "the tree.\n\n"
        "I went home the long way.",
        "later": "If anybody asks, I was never behind that tree.",
    },
    {
        "title": "The whole course",
        "text": "The pottery teacher has sprained her wrist. She wants me to teach the "
        "beginners.\n\n"
        "I said that there had been a mistake. \"You broke something, and you came "
        "back the next week,\" she said. \"That's the whole course.\"\n\n"
        "Eleven beginners. One of them made something terrible, and tried to hide it "
        "under her apron. I looked at it for a long time.\n\n"
        "\"That,\" I said, \"is a decision.\" You should have seen her stand up "
        "straight.",
        "later": "I'm a teacher now. It was one class. I've bought a cardigan.",
    },
    {
        "title": "The view",
        "text": "We got there. One chair, one window, and the whole street.\n\n"
        "Florian showed me how to watch. You pick somebody, and you wish them a "
        "good day, and you never tell them. His grandmother did forty every "
        "morning.\n\n"
        "Then he pointed down at the front step. \"That's where you stop, to fix "
        "your scarf,\" he said.\n\n"
        "\"She always started with you.\"",
        "later": "I stopped on the front step for a while this morning. Just in case.",
    },
    {
        "title": "Seven for supper",
        "text": "I had everybody round. Zuri arrived before I'd asked her. Florian "
        "had set off on Monday. Ignat brought a cake, and apologised for it. Anselm "
        "stood on one leg by the lamp, and three people hung their coats on him.\n\n"
        "Zib and the pottery teacher discussed how mild it was, with great feeling."
        "\n\n"
        "I've got six chairs, so I stood. I like to stand. You can see them all.\n\n"
        "Nobody said anything important. That's how I knew.",
        "later": "There's cake left. Ignat's sorry about it. It's delicious.",
    },
    {
        "title": "A new poster",
        "text": "There's a new poster by the post box. BEGINNERS' TRAPEZE. NO "
        "EXPERIENCE NEEDED.\n\n"
        "I've walked past it three times.\n\n"
        "I rang to ask about weight. \"How heavy is heavy?\" said the woman. I "
        "thought about it. \"Let's say, with a lot of conviction,\" I said.\n\n"
        "There was a pause. She said that they'd get a bigger net.\n\n"
        "I've told everyone, so now I have to go.",
        "later": "I walked past the trapeze poster again. It's started looking back.",
    },
]
