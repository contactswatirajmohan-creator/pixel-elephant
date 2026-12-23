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
    {
        "title": "The bigger net",
        "text": "They did get a bigger net. It was there when I came in, with a small "
        "bow on it.\n\n"
        "The trapeze teacher is called Odile. She's a flea. She used to be in a very "
        "famous circus, until the lights got brighter and people could see that it "
        "was real.\n\n"
        "\"Everybody is afraid of the jump,\" she said. \"The jump is nothing. The "
        "hard part is the ladder.\"\n\n"
        "I looked at the ladder. The ladder looked at me. We've agreed to start next "
        "week.",
        "later": "I've been introduced to the ladder. It was polite. It was cold.",
    },
    {
        "title": "Rung three",
        "text": "I got to the third rung. There are forty.\n\n"
        "From the third rung you can see over the piano. There's a sandwich back "
        "there. I don't think anybody knows.\n\n"
        "I came down and told Odile that I'd failed. She asked how high I'd ever been "
        "before. I thought about it. \"The kerb,\" I said.\n\n"
        "She wrote something in her book, and turned it round so I could see. It said, "
        "\"Personal best.\"",
        "later": "Three rungs. I can see things now. I know about the sandwich.",
    },
    {
        "title": "The wrong coat",
        "text": "After supper at mine, everybody went home in the wrong coat. It was "
        "dark, and they'd all been hanging on Anselm.\n\n"
        "Ignat got Zuri's. It has aerodynamic sleeves. He says he was home before he'd "
        "finished crying.\n\n"
        "Zuri got Florian's. She walked, for the first time in years. She saw a "
        "duck. She's told me about the duck four times.\n\n"
        "Nobody's in a hurry to swap back.",
        "later": "Zuri rang. It was about the duck.",
    },
    {
        "title": "Under the apron",
        "text": "The beginner who hid her pot is called Maud. She's a mole. She came "
        "back, and she'd brought the pot, in a hat box.\n\n"
        "\"I've been living with it,\" she said. \"I don't like it any more than I "
        "did. But I'd know it anywhere.\"\n\n"
        "I told the class that this was the whole lesson, and that they could all go "
        "home. They'd paid until nine, so we made ashtrays. Nobody smokes. They're "
        "for keys.",
        "later": "My keys have somewhere to live now. It leans. So do they.",
    },
    {
        "title": "A letter for nobody",
        "text": "There was a letter in my box today, for somebody called Mr. Quill. I "
        "asked around. No Mr. Quill has ever lived here.\n\n"
        "I couldn't open it, so I put it on the hall table with a sign. FOR MR. QUILL. "
        "NO HURRY.\n\n"
        "By evening, somebody had put a flower next to it. By bedtime there was a "
        "biscuit.\n\n"
        "I don't know who he is. But this building's on his side.",
        "later": "Still no Mr. Quill. We've dusted his letter.",
    },
    {
        "title": "Rung eleven",
        "text": "On the eleventh rung I made the mistake of thinking. I thought, "
        "\"What am I doing on the eleventh rung?\"\n\n"
        "I held on to the ladder with everything I've got, and I've got a lot. "
        "Twenty minutes went by. I could hear Odile not saying anything.\n\n"
        "Then a very small voice said, \"Which foot is the bravest?\"\n\n"
        "I'd never asked them. It's the back left. It went first, and the others "
        "came along, out of embarrassment.",
        "later": "It's my back left foot. The brave one. I've bought it a sock.",
    },
    {
        "title": "Zib's report",
        "text": "Zib has finished the report about us, and wanted me to check it "
        "before it goes home.\n\n"
        "It's two hundred pages. Chapter one is about queues. Chapter two is "
        "\"Saying Sorry To Furniture\". Chapter nine is all about toast, and it "
        "made me hungry, and then a bit emotional.\n\n"
        "The last page was empty. \"That is for what I did not understand,\" said "
        "Zib.\n\n"
        "\"What didn't you understand?\"\n\n"
        "\"Why I do not want to send it,\" said Zib.",
        "later": "Zib's report is still here. We're using it to prop up a window.",
    },
    {
        "title": "The low note",
        "text": "Ignat didn't cry at choir. All evening, nothing. We were very "
        "worried. The altos made him sit down.\n\n"
        "\"I'm all right,\" he kept saying. \"I think I'm just all right.\" He "
        "looked behind him, as if somebody had left it there.\n\n"
        "He didn't know what to do with his handkerchief. In the end he used it to "
        "clean everyone's glasses.\n\n"
        "On the last low note he looked at me, and I was in pieces. He "
        "handed me the handkerchief. It was very clean.",
        "later": "Ignat's fine. He keeps telling people. He's thrilled.",
    },
    {
        "title": "A room with two things",
        "text": "Anselm asked me round. He's had half a bowl in an empty room for "
        "weeks, and he wanted to talk about what comes next.\n\n"
        "I'd brought a chair. He looked at it from the door, and from the window, and "
        "from outside in the rain.\n\n"
        "\"It changes the bowl,\" he said. I said that I was sorry. \"No,\" he said. "
        "\"It makes it look like somebody's coming back.\"\n\n"
        "So he's keeping the chair. I walked home and noticed that I'd given away the "
        "seat I was going to sit on.",
        "later": "Anselm has a chair. He stands beside it. On one leg.",
    },
    {
        "title": "Mr. Quill",
        "text": "Somebody knocked. A very small gentleman, with a very large suitcase. "
        "He said, \"I'm Mr. Quill. I'm moving in on Friday. I sent a letter ahead, to "
        "say so. To myself. I like to have post when I arrive.\"\n\n"
        "Then he saw the hall table. There were nine flowers by then, and a cake.\n\n"
        "He took off his hat. He read the sign twice. NO HURRY.\n\n"
        "\"I was so nervous about this place,\" he said.",
        "later": "Mr. Quill's in number four. He's a hamster. He's got forty clocks.",
    },
    {
        "title": "Forty clocks",
        "text": "Mr. Quill's clocks all strike at the same time. Nearly. It takes "
        "about a minute and a half to be six o'clock.\n\n"
        "Florian came down to complain. It took him until eight, so he heard it "
        "twice more on the way.\n\n"
        "By the time he got to the door, he'd changed his mind. \"It's the first "
        "time that I've been early,\" he said. \"There's always one still "
        "going.\"\n\n"
        "They're having tea. I can hear it. It's six o'clock again.",
        "later": "Is it six? It's been six for a while.",
    },
    {
        "title": "Rung forty",
        "text": "I'm at the top. I'm writing this at the top.\n\n"
        "It's very quiet. The net has a small bow on it. From here you can see that "
        "somebody's written on top of the lamp, in tiny letters, \"Well done. Now "
        "look down.\"\n\n"
        "I looked down. They'd all come. Zuri, Ignat, Anselm, Zib, Maud, and Florian, "
        "who must have set off before I decided.\n\n"
        "Nobody shouted \"jump\". Ignat shouted, \"Take your time! We've got "
        "sandwiches!\"\n\n"
        "I came down by the ladder. Nobody minded. I'd like to be clear that nobody "
        "minded.",
        "later": "I've been to the top. I didn't jump. I'm still telling people.",
    },
    {
        "title": "Who catches",
        "text": "I asked Odile what happens after you let go. \"Somebody catches "
        "you,\" she said. I asked who. She said, \"That's the course.\"\n\n"
        "So this week we didn't climb. We stood on the floor in pairs, and one of us "
        "fell backwards.\n\n"
        "Nobody wanted to be with me. Not to be rude. It's physics.\n\n"
        "Then somebody stepped behind me and put up two small paws. It was Maud. "
        "\"I've carried that pot around for a month,\" she said. \"I'm "
        "stronger than I was.\"",
        "later": "I haven't fallen yet. I leaned. Maud says it was a good lean.",
    },
    {
        "title": "Letting go",
        "text": "I'll tell it quickly, because it was quick.\n\n"
        "Rung forty. The bar. My back left foot went first, in its sock. Then there "
        "wasn't any ladder.\n\n"
        "I'd thought that it would feel like falling. It felt like the moment when "
        "you've said a thing out loud, and the other person hasn't answered yet.\n\n"
        "Then six of them had me. Maud, and the whole back row of the choir, on two "
        "bars and a rope.\n\n"
        "There was a noise. It was the net, being relieved.",
        "later": "I flew. For about a second. I'd like it on my passport.",
    },
    {
        "title": "Terms and conditions",
        "text": "I've been thinking about what to do with all this courage. I took it "
        "to the bank.\n\n"
        "They've been charging me for an umbrella since the spring. I'd never said "
        "anything. I went up to the desk, with a lot of conviction, and I said, \"I "
        "do not have an umbrella.\"\n\n"
        "The lady looked it up. \"You're right,\" she said. \"I'm so sorry.\" And "
        "she gave it all back.\n\n"
        "I'd prepared for much more. I had a second page. I read it to her anyway. "
        "She said that it was very good.",
        "later": "I got my umbrella money back. I bought an umbrella.",
    },
    {
        "title": "A question on the stairs",
        "text": "Florian stopped me on the stairs. He'd been waiting there since "
        "Sunday, and he had a speech.\n\n"
        "He wants to give me his grandmother's list. All forty people, by window, and "
        "what she used to wish them. He knows it by heart, he says. He'd like "
        "somebody else to know it too.\n\n"
        "I read it on the step. Number twelve: \"The boy with the kite. More "
        "wind.\" Number thirty: \"Her, again. A day off.\"\n\n"
        "Then there was a new line at the end, in slow, fresh ink. Forty-one. "
        "\"Downstairs. Just the same as he is.\"",
        "later": "I've got a list of forty people to wish well. I'm on number nine.",
    },
    {
        "title": "Send it",
        "text": "Zib sent the report. We all went to watch it go. It's a small light, "
        "and then it's a smaller one.\n\n"
        "\"What did you put on the last page?\" I asked.\n\n"
        "\"I wrote that more research is needed,\" said Zib. \"Many years. It is "
        "very serious. I may need a sofa.\"\n\n"
        "Nobody said anything for a bit. Then Zuri said that it was quite mild, for "
        "the time of year, and Ignat had to go and stand behind a tree.",
        "later": "We're getting Zib a sofa. Florian's going to help carry it. Wish "
        "us luck.",
    },
    {
        "title": "The show",
        "text": "Odile's class gave a show. Maud was in the programme as \"Maud\". I "
        "was in it as \"Weather Permitting\".\n\n"
        "Anselm had put the other half of the bowl on the piano. Mr. Quill did the "
        "timing, so we started at seven for a minute and a half.\n\n"
        "I went up. I let go. They caught me, and the whole room breathed out, and I "
        "heard one person laugh out loud, from joy. I think it was me.\n\n"
        "Afterwards a very small mouse asked how I'd got so brave. I told her the "
        "truth. I walked past the poster four times.",
        "later": "There's a poster up for the next class. It's got my picture on it. "
        "I've walked past it six times.",
    },
]
