"""Everything the elephant says. Add, change or delete lines freely.

Keep the quotes around each line and the comma after it.
"""

LINES = {
    "picked up": [
        "Oh, we're doing this now. No, go ahead. I wasn't standing there for a reason.",
        "A little warning. A 'may I'. I was mid-thought.",
        "You lift with your knees, I hope. I have a reputation for being heavy.",
        "I had this spot exactly right. It took all morning.",
        "Fine. But I'm not going to pretend I was asked.",
        "Is this about the folder? I barely leaned on it.",
        "Put me near the window. Not that window. The other one.",
        "I've been carried by experts. This isn't that. But it's sincere.",
        "Wait. Did I leave the kettle on? No. I don't own a kettle. Carry on.",
    ],
    "tapped": [
        "Yes? I'm listening. I have the equipment for it.",
        "You tapped. I felt it. We both know it happened.",
        "If that was a hello, hello. If it was an accident, still hello.",
        "Tap twice and I'll get the list out. I like getting the list out.",
        "You've got good timing. I was about to be lonely, for a second.",
        "I felt that in my hat. I'm not wearing a hat. That's how much I felt it.",
        "Is this a social call? I'm asking because I'd like to have tidied.",
        "Present.",
    ],
    "off to bed": [
        "Goodnight. I've brought my own blanket. I bring it everywhere.",
        "Bed? I thought you'd never ask. Wake me if something's on fire, or on offer.",
        "Night. You should go too, you know. I'm only saying it because I'm right.",
        "I'll dream about us finishing everything. Then I'll dream about soup.",
    ],
    "morning": [
        "I slept so well that I've forgotten what I was worried about. Don't remind me.",
        "I'm up! I've folded the blanket. I've rolled the blanket. I've hidden it.",
    ],
    "woken up": [
        "I was resting my eyes. There's a difference, and you know it.",
        "I was in the middle of a dream. There was soup. Now there's no soup.",
        "Who wakes someone and then just looks at them?",
        "That was a power nap. You've released the power.",
        "I was asleep, and you were typing. One of us was having a better time.",
        "What year is it? Don't tell me. I'd like to guess from your posture.",
        "I'd just reached the good part. There was a staircase, and it was reasonable.",
    ],
    "put down": [
        "Here? You had the whole desktop, and you chose here?",
        "It's fine. I'll make it nice. I always make it nice.",
        "Who was here before me? It feels recently occupied.",
        "Good light. I'll give you that. The light is good.",
        "So this is where I live now. Nobody consulted the elephant.",
        "I can see everything from here. I'd like to unsee two of the file names.",
        "It's a quieter neighbourhood. Fewer icons. I could get used to this.",
        "You've put me next to the bin. I'm sure it doesn't mean anything.",
    ],
    "walking": [
        "There's a folder in my walking lane. I'm not going to say whose.",
        "This isn't pacing. Pacing is nervous. This is a constitutional.",
        "I walk away from an argument, and then I think of the perfect reply. Every time.",
        "I'm not going anywhere. I just like to look like I might.",
        "I went over there and came back. There's nothing over there. I've checked it for you.",
        "Four thousand steps. I have four legs, so I think it's fair to call it one thousand.",
        "If you walk with purpose, nobody asks. I've been walking with purpose for an hour.",
        "I forgot what I came over here for. Don't tell anyone. Elephants have a brand.",
    ],
    "sitting": [
        "I nodded at a cloud this morning. Nothing. It just drifted off. So that's how it is.",
        "You're doing fine, by the way. I'm only saying it once.",
        "If someone says 'no rush', how long is that? A day? I waited a day. There was a rush.",
        "I lent someone a pen in 2016. I think about that pen.",
        "Have you had any water? I'm asking for a friend. The friend is your head.",
        "I like sitting with you. Don't make it a whole thing.",
        "Shoulders. They're up by your ears again. Ears are my department.",
        "Someone said 'we should do lunch', and I put it in my diary. We have not done lunch.",
        "I held the lift for a person who was still quite far away. It got long for both of us.",
        "Look out of the window for a second. I'll keep an eye on things here.",
        "I've got a new spot on the step. An ant's already in it. We're working something out.",
        "If today's a bit much, do a bit less of it. Nobody audits this.",
    ],
    "thinking": [
        "People say 'let's catch up soon'. Name one person who has ever been caught up.",
        "I made a list of everything I need to do. Now I need to do the list.",
        "Someone waved, and I waved back. They were waving at someone else. I've moved on. It was 2019.",
        "You can start badly, you know. Nobody checks the first five minutes.",
        "'I'm five minutes away.' Nobody has ever been five minutes away. It's a feeling, not a distance.",
        "Why do we say 'sleep on it'? I slept on it. It's still there. Now it's flat.",
        "A man told me 'long story short', and then he told me the long story.",
        "Everyone's got a drawer. You know the one. I'd like to talk about the drawer.",
        "'No offence.' That's how you know to sit down.",
        "I wrote 'best wishes' on a card. Best? I haven't compared them. I panicked.",
        "The hard part's usually the first line. After that, you're just someone who's doing it.",
        "You hold a door, and they don't say thank you. So now I live there. In that moment.",
    ],
}

# The very first time you meet
FIRST_MEETING = "Hello. I'm the elephant. I live here now. We don't have to make it weird."

# What it says in the window where you introduce yourselves.
# {you} is your name, and {me} is the elephant's name.
MEETING = {
    "hello": "So. We live together, and I don't know your name. That's on both of us. What should I call you?",
    "hello again": "Changed your mind? Good. I've changed mine about soup. Start with your name.",
    "your name: given": "{you}. I'll remember that. Remembering is more or less my whole thing.",
    "your name: skipped": "Mysterious. Fine. I'll just look at you meaningfully.",
    "my name": "Now, what am I called? Choose carefully. I'll be hearing it a lot.",
    "my name: given": "{me}. Yes. I've got the ears for it.",
    "my name: skipped": "No rush. I've been 'the elephant' for years. It's steady work.",
    "goals": "What do you want from life? Big or small. You can add more than one.",
    "goals: given": "Good. Those are going on the wall. I don't have a wall. They're going on it.",
    "goals: skipped": "Nothing yet? Some of the best ones turn up late and don't even apologise.",
    "habits": "What should we do most days? I've started a list. Remove anything that sounds like a lie.",
    "habits: given": "A respectable list. I've seen longer ones. They didn't end well.",
    "habits: a lot": "That's a lot of habits. Three good ones beat eight guilty ones. But I'll carry them.",
    "habits: skipped": "No habits. Bold. We'll just stand here, then.",
    "less of": "Anything you'd like to do less of? I won't keep score. I'll only raise an eyebrow.",
    "less of: given": "Understood. I'll say nothing. I'll say it quite loudly.",
    "less of: skipped": "Nothing to confess. Interesting. I'm writing down 'interesting'.",
    "goodbye": "That's us introduced. It all stays on this Mac. To change any of it, right click me.",
}

# What it says at the top of your habit list.
LIST_OPENS = {
    "none yet": [
        "Here we are. Nothing ticked. A clean sheet. I love a clean sheet.",
        "The list. No pressure. The list doesn't know what time it is.",
        "Pick an easy one first. That's not cheating. That's strategy.",
        "Start anywhere. The top is just where the list happens to begin.",
    ],
    "some": [
        "Back again. Good. The list was asking about you.",
        "Look at that. Some of these are done. By you. In real life.",
        "Go on, then. What did you do? Leave nothing out.",
        "You came back to the list on purpose. The list is trying to be cool about it.",
    ],
    "all": [
        "It's all done. You've only come back to look at it. I do that too.",
        "Nothing left to tick. We could just stand here and be proud.",
    ],
    "no habits": [
        "This is a list with nothing on it. Technically, that's just paper.",
    ],
}

# When you tick a habit. If the habit contains the word on the left, it uses
# those lines. Otherwise it uses "anything".
TICKED = {
    "water": [
        "Water. Look at you. Practically a houseplant.",
        "Good. I drink forty gallons a day and nobody claps. But good.",
        "Hydrated. You can already see it in the typing.",
        "A glass of water. The original life hack. Fish won't shut up about it.",
    ],
    "exercise": [
        "You exercised? On purpose? With nobody chasing you?",
        "Good. I did a lap of the desktop in solidarity. A short lap.",
        "Look at you, using the legs. That's what they're for.",
        "You moved, and nothing was on fire. That's discipline.",
    ],
    "meal": [
        "A proper meal. Did you sit down for it? Don't tell me. Let me have this.",
        "Something green was involved. I can tell. I'm very moved.",
        "You fed yourself properly. Somewhere, somebody's grandmother just sat up straight.",
        "Good. A handful of crackers over the sink is not a meal. This was a meal.",
    ],
    "kind": [
        "Someone's day got better, and they'll never know I was in on it.",
        "Kindness. No witnesses, no paperwork. That's the real kind.",
        "They'll be thinking about that at bedtime. People do. They just never report back.",
        "That was nice of you. I'm not going to make a speech. I had one ready.",
    ],
    "anything": [
        "Done. You said you would, and then you did. Do you know how rare that is?",
        "Ticked. I heard the pen. There's no pen. I heard it.",
        "Good. I'd have put it off until Thursday.",
        "There it goes. One less thing following you around the house.",
        "You made that look easy. I know it wasn't. I was watching your face.",
        "Tick. That's my favourite sound that isn't soup.",
        "And nobody made you. I'd have noticed. I notice everything.",
        "That's one more than none. I've done the maths twice.",
        "Lovely. I'm nodding. You can't see it, but it's a big nod.",
    ],
}

UNTICKED = [
    "Unticked. We'll say no more about it.",
    "An honest correction. I respect that more than the tick.",
    "Gone. It never happened. I've already forgotten which one.",
]

ALL_DONE = [
    "That's all of them. ALL of them. I'd throw my hat in the air. Get me a hat.",
    "The whole list! I'm telling everyone. I don't know anyone. I'm telling the folder.",
    "Everything. Done. I did a little hop. If anyone asks, it was a big hop.",
    "All of it. I looked for one that you'd missed. I looked quite hard. Nothing.",
]

# What it says about your last seven days, by how many of them have a tick.
WEEK = {
    "0 days": [
        "A blank week. Very minimalist. People pay for that.",
        "Nothing here yet. That's not a verdict. It's just an empty page with good posture.",
    ],
    "1 to 2 days": [
        "It's started. Everything good looks a bit empty at the beginning. Look at the moon.",
        "A star or two. That's how every sky starts. I looked it up.",
    ],
    "3 to 5 days": [
        "That's a proper week. It has a shape. I'm a big fan of shapes.",
        "Some days yes, some days no. That's called a life. I like yours.",
    ],
    "6 to 7 days": [
        "Look at this. LOOK at it. I'd frame it, but you'd have to buy the frame.",
        "Nearly every day. I've run out of eyebrows to raise. I never had any. Still.",
    ],
}

# When you click a day in that week.
DAY = {
    "nothing": [
        "Nothing written down. Maybe you rested. Maybe you forgot to tell me. Both are allowed.",
        "A quiet one. I probably napped through it too.",
    ],
    "some": [
        "Here's what you did. You did these. Nobody can take them back.",
        "Not bad for a day that also had everything else in it.",
    ],
    "all": [
        "Everything. The whole list. I still think about this day.",
    ],
}

# "Sit with me". {task} is what you typed, {Time} is how long is left, and
# {length} is how long you chose, or {Length} at the start of a sentence.
COMPANY = {
    "asking": [
        "I've got paperwork anyway. What are you working on?",
        "I'll bring my papers. What's yours? You can leave it blank. I won't pry.",
    ],
    "start": [
        "Right. {Length}. You do yours, I'll do mine.",
        "{Length}. I'm opening the file. It's a thick file. Off we go.",
    ],
    "start with task": [
        "\"{task}\". Good. {Length}. You do yours, I'll do mine.",
        "\"{task}\". {Length}. I'll be right here, pretending to understand this form.",
    ],
    "time left": [
        "{Time} to go. I'm on page one. It's a good page.",
        "{Time} left. I wasn't watching the clock. I was near the clock.",
        "{Time}. Go on. I've just found a mistake in section four. It's mine.",
    ],
    "finished": [
        "{Length}. I filed one leaf. We don't have to compare.",
        "That's {length}. You did that. I witnessed it. I can sign something.",
        "{Length}, done. Stand up. Stretch. I'd join you, but I'm already magnificent.",
    ],
    "stopped": [
        "Stopping. Fine. That's fine. *sigh* No, that was a yawn.",
        "We'll call it there. Some of it is more than none of it.",
    ],
}

# Adventures. {Time} and {time} are how long he'll be, such as "40 minutes"
GOODBYE = [
    "That was a really good week. I've packed a bag. Don't make a scene.",
    "You did all that? Right. I'm going on an adventure. I'll bring you something.",
    "A week like that has consequences. Good ones. I'm off. Water the folder.",
]
FIRST_GOODBYE = "I've got a map now. I'm going to go and look at the edge of it. Back soon."
SIGN_SAYS = [
    "GONE OUT. Back in {time}. This is a sign. It can't answer questions.",
    "Back in {time}. I've left notes for every occasion. Yes, this one too.",
    "Out on an adventure. {Time} to go. Please don't sit in my spot.",
]
HOME_AGAIN = [
    "I'm back! I brought you something. Double click me. Quickly. It's humming.",
    "Home. My feet are finished. Double click me, there's something for you.",
    "You'll never guess where I've been. Double click me and I'll put it on the shelf.",
]

# The words at the top of your map
MAP = {
    "opens": [
        "Here's where we are. Some of it is fog. That's not a criticism.",
        "The map. I've walked it. My feet have opinions.",
        "Pick a road. Any road. I've brought snacks for all of them.",
    ],
    "no goals": [
        "A map with nowhere to go. That's just a drawing of weather.",
        "Tell me where we're going. I've already got my scarf on.",
    ],
    "big": [
        "The big ones. You don't do these. You do pieces of them.",
        "A year is a long road. I've packed for it. Mostly buns.",
    ],
    "on the moon": [
        "I said not to click it. Well, you're here now. Sit. Look at that.",
        "You found it. Nobody finds it. This is where I come to think about you.",
        "Quiet, isn't it? They're yours. I only come up to polish them.",
    ],
    "life": [
        "I can see it from my bed. It's the first thing I read in the morning.",
        "No deadlines on this one. It's only here so that we know which way is up.",
    ],
    "edit life": [
        "Change it. I've got a pencil with a very big rubber on it.",
    ],
    "new life goal": [
        "It's on my wall. I pressed the pin in with my forehead.",
        "Oh, I like that one. I'm going to look at it tonight.",
    ],
    "note is full": [
        "The note's full. Eight dreams. That's more than I have in a week.",
    ],
    "moved to the year": [
        "It came down off the wall. It's happening, then. I need a minute.",
    ],
    "moved to the note": [
        "On my wall. It doesn't have to hurry up there.",
    ],
    "no big goals": [
        "A whole year, with nothing in it. I'm not nervous. You're nervous.",
    ],
    "new big goal": [
        "That's a proper one. Now let's cut it up, before it sees us coming.",
    ],
    "made big": [
        "It's for the year now. It was never going to fit in a month. It's not its fault.",
    ],
    "big is full": [
        "Eight goals for one year. That's a lot of year. Put one away first.",
    ],
    "break down": [
        "Nobody eats a whole cake. Well. Nobody admits it. Pick a slice.",
    ],
    "put away": [
        "Put away, not thrown away. I've got a drawer for it.",
        "It's in the drawer. If you miss it, it'll be there. I dust.",
    ],
    "back again": [
        "And it's back. It says it never doubted you.",
    ],
    "no room": [
        "There's no room for that one yet. Finish something, or put one away.",
    ],
    "chain": [
        "Everything you want, on one set of stairs. I'll be on the bottom one, with a bun.",
        "Life at the top, today at the bottom. Today's the only one I can reach.",
    ],
    "new branch": [
        "It's on the tree. You can add another one, or break this one down.",
        "Got it. I've tied it on with a small knot.",
    ],
    "fresh": [
        "Starting again is allowed. I do it every Tuesday, around lunch.",
    ],
    "fresh start": [
        "Everything's in the drawer, safe. Now, from the top: what do you want?",
    ],
    "ideas": [
        "A box of small brave things. Flip through. Nobody's watching. I'm watching.",
    ],
    "idea today": [
        "It's on today's list, with a door next to it. I've oiled the hinge.",
    ],
    "letters": [
        "Post. I love post. It's like a pop-up that waited until you were ready.",
        "This one's from me. I could've just told you. It's better in an envelope.",
    ],
    "write": [
        "I'll look at the wall while you write. It's a good wall.",
        "Take your time. I'm not reading over your shoulder. I can't reach.",
    ],
    "question": [
        "No rush. No marks. I only want to know if it's you or me who reads the news.",
    ],
    "letter sealed": [
        "It's sealed. I'll read it tonight, in my coat.",
        "Got it. I've put it with the others. There's a ribbon.",
    ],
    "door is open": [
        "You've already opened today's door. Leave some for tomorrow.",
    ],
    "idea this week": [
        "In your week. Future you is going to be a bit annoyed, and then glad.",
    ],
    "world": [
        "My world. Some of it's still dark. That's where you come in.",
        "Finish your day, and I go out. Come back, and there's a postcard.",
    ],
    "day done": [
        "That was today's last one! I'm going out. There'll be a postcard.",
        "All of today, finished. Two lanterns! Look in World.",
    ],
    "look back": [
        "Every day grows into something. Click one to visit it. Bring snacks.",
        "Your month, from up here. Some days stayed small. I like those ones too.",
    ],
    "one day": [
        "One whole day. You were in it. I saw you.",
        "This one again! I liked this one. I say that about all of them.",
    ],
    "one week": [
        "Seven days, up close. I'm not judging. I'm only the museum guide.",
        "Here's how that one went. I remember it well. I was napping for most of it.",
    ],
    "about": [
        "You want to know how I work. Nobody's ever asked to see the manual.",
    ],
    "new goal": [
        "It's on the map now. That makes it a place. We can walk to a place.",
        "Good one. Now make the first step small. Embarrassingly small.",
    ],
    "map is full": [
        "That's four on the map already. Finish one, or put one away. Four is plenty.",
        "This month is full. Finish one, or give it a later month in the calendar.",
    ],
    "waits": [
        "It can wait there. I've left it a chair and a biscuit.",
        "In the calendar. Future you has been told, and is acting surprised.",
    ],
    "month is full": [
        "That month has four already. Months are smaller than they look.",
    ],
    "month came": [
        "New month. The goals you left waiting have turned up. They were early.",
    ],
    "three is plenty": [
        "Three is plenty. Untick one first. Nothing is for everything.",
    ],
    "shops": [
        "I like it here. It smells of icing and other people's coats.",
        "I'm only looking. I've been only looking since about four o'clock.",
        "You earned these coins. I only carried them. They're heavier than you'd think.",
    ],
    "presents": [
        "Presents. Some are from you, and some are from me. I've lost count. I haven't.",
        "Everything here was somebody thinking of somebody.",
    ],
    "why": [
        "For me? You didn't have to. I'm glad that you did.",
    ],
    "talk": [
        "You've read it as well! Sit down. No, there. Start from the beginning.",
    ],
    "books": [
        "Your shelf. I dust it. I don't look inside. I look a bit.",
        "Every book here is one you got to the end of. Do you know how rare that is?",
        "I like a shelf that isn't full. It means that something's coming.",
    ],
    "no books yet": [
        "It's empty for now. I've dusted it twice, so it'll be ready.",
        "An empty shelf isn't sad. It's early.",
    ],
    "edit book": [
        "What did you think? One line's fine. So is four pages. I've cleared my evening.",
        "Don't be clever. Just tell me how it was.",
    ],
    "book shelved": [
        "There. It looks like it's always lived there. Now, I owe you a story.",
        "On the shelf it goes. One in, one out. It's my turn to tell you one.",
    ],
    "book saved": [
        "Changed. You're allowed to think something else about it now.",
        "Got it. I'll keep both of you: the one who wrote it, and the one who fixed it.",
    ],
    "book put away": [
        "It's off the shelf, and safe. It's at the bottom of the list, if you want it.",
    ],
    "heard your answer": [
        "I hadn't thought of that. I've written it in the front of my copy.",
        "Yes. That. I knew there was a word for it, and it was all of yours.",
    ],
    "off to the library": [
        "It's opening in your browser. Take your time. I'm a slow reader too.",
    ],
    "not enough coins": [
        "Not quite yet. It'll wait. I've asked it to look unpopular.",
        "A few more. I've put it behind the scarves, where nobody looks.",
    ],
    "dressed": [
        "How do I look? Don't answer. I can see a window from here.",
        "It fits. It fits like it was made for somebody very near me.",
    ],
    "undressed": [
        "Back to me, then. I'd forgotten about me. I'm quite good.",
    ],
    "kept your note": [
        "I've read it twice. I'm keeping it somewhere dry.",
    ],
    "unwrapped": [
        "You opened it! I watched the whole thing. I didn't blink.",
    ],
    "day": [
        "Tasks on the left are for one day. Habits on the right are for every day.",
    ],
    "new task": [
        "It's on today's list. I've sharpened a pencil for the tick.",
    ],
    "free day": [
        "No tasks today. That's not laziness. That's a gap in the traffic.",
        "A day with no tasks. Finished before breakfast. Very efficient.",
    ],
    "no new habit": [
        "We've got that one already, or there's no room. Eight is a lot of every day.",
    ],
    "new habit": [
        "A new habit. I'll pretend we've always done this. That helps.",
    ],
    "new step": [
        "One more stone in the road. I tested it. It holds.",
        "That's a step. I like a step. You know where you are with a step.",
        "Noted. If it takes more than an afternoon, it might be two steps.",
    ],
    "step done": [
        "You did it. Look at the fog go. It knows when it's beaten.",
        "That's a real thing, done by a real person. I saw it. I'm a witness.",
        "One step. The road's shorter now. That's just maths.",
        "Done! They can't take a day off you when you did that in it.",
    ],
    "goal done": [
        "We're here. We're actually here. Don't talk to me, I've got fog in my eye.",
        "You said you would, and then you did. Do you know how rare that is?",
    ],
    "outside": [
        "Which way? I've dressed for both.",
        "Smell that? That's outside. They've had it for ages.",
    ],
    "park": [
        "Act normal. Is Pronto here? Don't look. Did you look?",
        "The park! Everyone I know, and grass.",
        "I'm only here for the swing. And the bench. And whoever's on the bench.",
    ],
    "learned something": [
        "I knew that. I didn't. I do now.",
        "I'm going to say that at a party. I need to go to a party.",
        "That's gone straight in. Something else fell out. It's fine.",
        "Write that down. I can't, I've got feet.",
    ],
    "guess first": [
        "Ooh, a question. I know this one. I don't.",
        "Guess! I always guess. I've been right twice.",
    ],
    "card kept": [
        "In the chest. It's next to a button and half a biscuit.",
        "Treasure. The kind that doesn't jingle.",
    ],
    "card taken out": [
        "Out it comes. You can always put it back.",
    ],
    "everybody talked": [
        "That's everybody. Five facts! My head's a different shape. Feel it.",
    ],
    "home": [
        "Come in, come in. Shoes off. All of them.",
        "This is where I keep everything you've given me. And the toaster.",
        "Please don't touch the jar. You can touch the jar. Gently.",
    ],
    "into bed": [
        "Oh. Oh, that's the good side. Leave the door open a bit. Bit more. Perfect.",
        "I'm only getting in to keep it warm. For later. For me.",
        "Goodnight. If you hear a trombone, it's a dream, or I've bought one.",
        "Tuck in the corner. No, the other one. You're very good at this.",
    ],
    "out of bed": [
        "I'm up. I was up. I was up on the inside.",
        "Five more minutes. That was a statement, but I'll take it as a question.",
    ],
    "luck": [
        "Your luck. I don't make it. I just hold the doors.",
        "Every door here is something you did when you could have not.",
        "Most of it is only showing up, and telling somebody. I've looked into it.",
    ],
    "good thing": [
        "Oh, that's good. Say it again. No, I heard it. I just liked it.",
        "Written down. Now it can't pretend that it didn't happen.",
    ],
    "him": [
        "You asked about me. I'd assumed that nobody would. Sit down.",
        "I also have a life. It's mostly pottery.",
        "I don't like to talk about myself. Here are my notes.",
    ],
    "planning": [
        "What matters this week? Not everything. Everything isn't a plan.",
        "Pick a few. If you pick seven, I'll respect you, but I'll worry.",
    ],
    "week planned": [
        "That's a week with a shape. Most weeks are just a puddle.",
        "Good. Now I know what to be proud of, and when.",
    ],
    "week is full": [
        "That's seven. The week only has seven days. I counted them twice.",
    ],
    "week done": [
        "The whole week's plan. Done. I'd like to speak to whoever's in charge of medals.",
        "Everything you picked, you did. Nobody's stealing this week. Let them try.",
    ],
    "planned": [
        "It's got a day now. When that day comes, it'll be on your list. I'll see to it.",
    ],
    "not today": [
        "No day for that one, then. It'll still be here. It's very patient.",
    ],
    "undone": [
        "Not done yet? Fine. The story stays where it is. No refunds, no returns.",
    ],
}

# The first time the map opens by itself, and when something new turns up
NEW_MAP = "I've made you a map. It's mostly fog. The fog is honest."
FOUND_PAGE = "Wait. I found something. See it on the map >"
# The headlines are real and often sad, so these joke about the paper, never the news
NEWS_IS_HERE = [
    "The news came. Ten headlines, and then it stops. I like that it stops.",
    "I got you the news. I walked all the way to the edge of the screen for it.",
    "Today's paper. It has a last page. You'd be amazed how rare that is now.",
    "Ten headlines, folded neatly. You're allowed to read just one.",
    "Your news is here. Read one properly and you're ahead of everyone I know.",
]
READ_NEWS = "Read the news >"
NEWS = {
    "here": [
        "Pick one and read it properly. That's the whole assignment.",
        "Ten. Not eleven. When you get to the end, you're done.",
        "You don't have to carry all of it. You only have to know about it.",
        "I read them all. I have follow-up questions. I'll wait.",
    ],
    "old": [
        "I keep every page. You never know when you'll need a Tuesday.",
        "This is how the world looked that day. I've kept it flat, under the rug.",
    ],
    "fetching": ["I've gone to get it. Stand there. Look casual."],
    "nothing": [
        "The news didn't come. It might be the internet. It wasn't me.",
        "No paper today, so far. I checked under the mat. There's no mat.",
    ],
}
SEE_SHELF = "See what I brought you >"
PLAN_WEEK = "Plan my week >"
PICK_TODAY = "Pick one for today >"
NEW_SHOPS = "There are shops now. You have coins, from before. I counted. And there's a gift."
NEW_HOUSE = "This is my home. I've tidied. Don't open anything that's closed."
BOOK_NEWS = [
    "I've read a bit more. I've got something to say, and I'd like you sitting down.",
    "About that book you gave me. I have feelings. They're in order.",
    "I stayed up reading. I regret nothing. I regret some of it.",
]
HEAR_ABOUT_IT = "Hear about it >"
GIFT_WAITING = [
    "I got you something. It's small. Don't get excited. Get a bit excited.",
    "There's a present on my front step. It's not for me. I checked the label twice.",
    "It's present day. I made that up, but I'm sticking to it.",
]
OPEN_GIFT = "Open it >"
SEE_GIFT = "A present for you >"
NEW_CALENDAR = "There's a calendar now. January's empty. It's looking at you."
MONTH_CAME = "It's {month}. The goals you left waiting for it have arrived."
SEE_MONTH = "See this month >"
NEW_WORLD = "I've got a whole world out here, and it's mostly dark. Bring lanterns."
SEE_PLACE = "A new place has opened >"
SEE_CARD = "I sent you a postcard >"
NEW_LOOK_BACK = "Your days have pictures now. Tick habits, and they grow into something enormous."
NEW_LETTERS = "I've written you a letter. There's a page for them now. It's got a flap."
NEW_BIG_GOALS = "Your big goals have their own page now. We'll cut them into months."
NEW_YEAR = "I've put what you want from life on my wall, where I can see it from bed."
NEW_PARK = "There's a park! With my friends in it. Click one. Not Pronto first. Fine. Pronto."
NEW_VIEW = "Look! You can see everything from up here. Click somewhere, and I'll walk."
NEW_TREE = "All your goals, on one tree. Life at the top, today at the bottom."
NEW_BUTTONS = "I've put buttons along the top. You can go anywhere now. Even back."
ON_THE_MOVE = "Can't stop, I'm walking. Ask me again when I've stood still for a bit."
NEW_LUCK = "Two new pages: Luck, and Him. I'm Him. Start wherever you like."
SEE_DOOR = "See what's behind it >"
SEE_HIM = "Something happened to me >"

# Your luck. It never promises that a brave thing will lead to a good one
HOW_LUCK_WORKS = (
    "Once a day, there's a small brave thing on your list. It's the one with a "
    "door. Do it, and the door opens. Don't fancy it? Ask for another, or leave "
    "it. I won't say a word.\n\n"
    "When something good happens, write it down here. I'll show you which doors "
    "you'd already opened.\n\n"
    "I can't promise you luck. Nobody can. But it has to come in somewhere, and "
    "a wall has never let anybody in."
)
LUCK_ENDING = (
    "\n\nI'm not saying that one led to the other. I'm just putting them on the "
    "same page."
)
NO_DOORS_BEFORE = "No doors before that one. Some luck just lets itself in. Keep it."
DOOR_OPENED = [
    "You did it. Whatever happens next, that part's finished, and it's yours.",
    "That took something. I saw it. Go on, look behind the door.",
    "A door! In the actual sky! You did that before most people had thought about it.",
    "Brave. Small, but brave. Most brave things are small, up close.",
]
DOOR_SWAPPED = [
    "Not that one. Fair. How about this?",
    "Another. I've got a whole drawer of these.",
    "That one wasn't you. Try this one on.",
]
ASK_ABOUT_LUCK = [
    "Did anything good happen this week? Small counts. Small is most of it.",
    "Tell me one good thing. I'll write it next to your doors.",
]
WRITE_IT_DOWN = "Write it down >"
HE_HAS_NEWS = [
    "Something happened to me. You don't have to ask. But you could ask.",
    "I've had a day. Do you want to hear about it? I've already started.",
    "Not everything is about you. Some of it's about me. There's news.",
    "I wasn't going to bring it up. I'm bringing it up.",
]
TELL_ME = "Go on, tell me >"
LETTER_CAME = [
    "There's a letter for you. I know who it's from. I'm not going to say.",
    "Post! It's got your name on it. The handwriting's very good.",
    "I've written to you. I could tell you what's in it, but I've already sealed it.",
]
OPEN_LETTER = "Open it >"
SEE_LETTER = "There's a letter for you >"
NEW_WEEK = "You can plan your week now. I've made room between the clouds."
ASK_ABOUT_WEEK = [
    "New week. Nobody's touched it yet. Double click me and we'll plan it.",
    "What matters this week? Double click me. Bring a small answer.",
]
WEEK_DONE = [
    "That's everything you picked for the week. All of it. I need to sit down.",
]
DAY_DONE = [
    "That's today's list. FINISHED. I've got fireworks for this. Stand back.",
    "All your tasks! I'm off out to celebrate. I'll send you a postcard.",
    "The last one! I had these fireworks ready since breakfast. I believed in you.",
    "Done. The whole day. Two lanterns for that, and I'm carrying both.",
    "You finished TODAY. Do you know how few people finish today? I've asked around.",
]
NEW_TASK = [
    "It's on the list. I've sharpened a pencil for the tick.",
    "Good. Written down, it can't creep up on you.",
    "Got it. Finish today's list, and there are fireworks. Actual ones.",
]
ASK_FOR_TASK = (
    "What needs doing today? Small counts. If it has a time, put it at the end, like "
    "\"call the bank 3pm\", and I'll tell you when it's time."
)
SEE_LIST = "Today's list >"
TIME_FOR_TASK = [
    "It's time: \"{task}\". I'm only passing it on.",
    "You wrote \"{task}\", and the clock has caught up with you. No rush. Some rush.",
    "Psst. \"{task}\". That's now. I'll hold your tea.",
    "\"{task}\". It's now o'clock.",
    "A message from this morning's you: \"{task}\". They seemed very sure.",
]
ASK_FOR_HABIT = "What would you like to do every day? Small enough for a bad day, too."
HAVE_HABIT = "We've got that one already. I like that you're keen."
WHAT_FOR = "What's it for?"
THREE_IS_PLENTY = "Three is plenty. Untick one first."
WEEK_IS_FULL = "That's seven for this week already. It'll keep."
NEW_HABIT = [
    "A new habit. I'll pretend we've always done this. That helps.",
    "Every day, then. I'll be here. I'm always here. I live here.",
]
FREE_DAY = [
    "No tasks today. That's not laziness. That's a gap in the traffic.",
    "Nothing on the list. Good. I've cleared my schedule to admire it.",
    "A day with no tasks. Finished before breakfast. Very efficient.",
]
NEW_PROGRESS = "Everything on one page, and five buttons, not eleven. Click any line to open it."
NOT_TODAY = "Not today, then. It's still in your week, or in your odds and ends."
STEP_DONE = [
    "A step! On the actual road! Come and see where we are.",
    "You did the thing. Not a thing. The thing.",
    "Done. Somewhere, some fog has just had very bad news.",
    "That's one stone behind us. Turn round and look at it. No, really. Look.",
]

# Every few remarks, it says something about you instead.
# A line is only used if you gave that answer.
ABOUT_YOU = [
    "{you}. No, nothing. I was just checking it still works.",
    "I told the wallpaper about you, {you}. Only good things. It didn't ask.",
    "You look like you're thinking, {you}. Don't let me stop you. I just wanted to be included.",
    "{me}. I say it to myself sometimes. It holds up.",
    "I'm not saying anything about \"{less}\". I'm just standing here. Near it. Silently.",
    "\"{less}\" called. I said you were out.",
    "Quick question about \"{less}\". No question, actually. I just wanted to say it out loud.",
]

# When you come back. {time} becomes "nine hours", and {Time} becomes "An hour".
AWAY = {
    "minutes": [
        "That was quick. Did you forget something, or did you miss me? Don't answer.",
        "{Time}. I'd only just got used to the quiet.",
        "Back already? I was about to take up a hobby.",
    ],
    "hours": [
        "{Time}. I reorganised the desktop in my head. It's much better in there.",
        "{Time}. I ate a cloud. It was fine. It needed salt.",
        "You were gone {time}. I wasn't counting. The clock was counting. I was near the clock.",
        "{Time}. A pop-up came by. We both pretended to be busy. Exhausting.",
        "Oh, you're back. I found the good corner while you were out. I'll show you when I'm ready.",
    ],
    "days": [
        "{Time}. I assumed you'd joined a band. How's the band?",
        "{Time}. I started a diary. You come up. Mostly fairly.",
        "{Time}. A perfectly normal amount of time. I've said that to myself more than once.",
    ],
    "weeks": [
        "No, no, sit. I only planned a whole dinner.",
        "{Time}. I told everyone you were travelling. Very glamorous. Play along.",
        "{Time}. I practised being casual about this. How am I doing?",
    ],
}

# When you click "Find my elephant"
FOUND = [
    "You called? I was right here. I've been right here the whole time.",
    "There's a window on my head. I didn't want to bring it up.",
    "You lost an elephant. On a desktop. I want you to sit with that.",
    "Yes, hello. Ten seconds. I've left something on the stove.",
    "I wasn't hiding. If I were hiding, you'd know. Well. You wouldn't.",
]

# One of these arrives every couple of hours.
# "look up" is the trail to follow if it catches your interest.
FACTS = [
    # --- Space ---
    {
        "text": "The night sky is dark, and that's a clue. If the universe were endless, ageless and still, every gap between stars would glow. Part of the answer is that it all had a beginning.",
        "look up": "Olbers' paradox",
        # scientificamerican.com/article/why-is-the-night-sky-dark-olbers
    },
    {
        "text": "In 2004 a dead star 50,000 light years away had one bad day, and it disturbed the top of our atmosphere. And I'm told I overreact.",
        "look up": "SGR 1806-20",
        # cfa.harvard.edu/news/blast-affected-earth-halfway-across-milky-way
    },
    {
        "text": "Something enormous is tugging at our galaxy, and our own Milky Way is blocking the view of it. We are standing in our own light.",
        "look up": "Great Attractor",
        # en.wikipedia.org/wiki/Great_Attractor
    },
    # --- Psychology ---
    {
        "text": "People picked a photo, were secretly handed the other one, and explained in detail why they'd chosen it. Only about a quarter noticed. So how sure are you about lunch?",
        "look up": "Choice blindness",
        # scientificamerican.com/article/when-free-choice-is-an-illusion
    },
    {
        "text": "Interrupt someone halfway through a task and they tend to drift back to it. So the trick isn't finishing. It's starting badly, then being interrupted.",
        "look up": "Ovsiankina effect",
        # doi.org/10.1057/s41599-025-05000-w (a 2025 review of the studies)
    },
    # --- AI ---
    {
        "text": "In 1913 a mathematician worked through 20,000 letters of a Pushkin novel by hand, to see how each depends on the last. Language models grew from that idea. I can't get through a menu.",
        "look up": "Markov chain",
        # spectrum.ieee.org/andrey-markov-and-claude-shannon-built-the-first-language-generation-models
    },
    {
        "text": "One of the first chatbots mostly turned your words into questions. Its maker's secretary, who had watched him build it, asked him to leave the room so they could talk.",
        "look up": "ELIZA effect",
        # spectrum.ieee.org/why-people-demanded-privacy-to-confide-in-the-worlds-first-chatbot
    },
    {
        "text": "Chess turned out to be easy for machines. Folding a towel is the hard one. Everything you do without thinking took evolution the longest to work out.",
        "look up": "Moravec's paradox",
        # en.wikipedia.org/wiki/Moravec%27s_paradox
    },
    # --- Technology ---
    {
        "text": "A film star and a composer patented a way to stop torpedo signals being jammed, using a mechanism like a player piano roll. The navy said no. The idea came back years later.",
        "look up": "Frequency-hopping spread spectrum",
        # aps.org/publications/apsnews/201106/physicshistory.cfm
    },
    {
        "text": "A 2,000-year-old shipwreck held a bronze machine with at least 30 gears that could predict eclipses. Then, for about a thousand years, nothing we know of comes close.",
        "look up": "Antikythera mechanism",
        # scientificamerican.com/article/decoding-an-ancient-computer
    },
    {
        "text": "Steam engines got better at saving coal, and Britain burned more coal. Making something efficient can make us use more of it. Think about that next time you save time.",
        "look up": "Jevons paradox",
        # en.wikipedia.org/wiki/Jevons_paradox
    },
    # --- Environment ---
    {
        "text": "The Amazon is fertilised by the Sahara. Dust from a dried-up lake in Chad crosses an ocean and replaces the nutrients the rain washes away. No thank-you note, I assume.",
        "look up": "Bodélé Depression",
        # cmns.umd.edu/news-events/news/massive-amounts-saharan-dust-fertilize-amazon-rainforest
    },
    {
        "text": "Forest elephants snack on the small trees, so the big, dense ones win and store more carbon. Without us, African rainforests might hold 6 to 9 percent less. I'm not bragging. It was peer reviewed.",
        "look up": "African forest elephant",
        # news.mongabay.com/2023/01/elephants-promote-jumbo-trees-boosting-the-carbon-stores-in-africas-forests
    },
    {
        "text": "When a whale dies and sinks, its skeleton can feed a small city of creatures for decades. Some of them eat only bone. Everyone's got a niche.",
        "look up": "Whale fall",
        # oceanservice.noaa.gov/facts/whale-fall.html
    },
    {
        "text": "There's a forest in Utah that is one tree. About 47,000 trunks, one plant. Imagine the group chat.",
        "look up": "Pando (tree)",
        # qanr.usu.edu/western-aspen-alliance/pando/sizing-up
    },
]

# Every fourth fact is a book instead.
BOOKS = [
    {
        "text": "You like Dostoevsky, so: White Nights. It's short. A lonely dreamer meets a stranger in the dark, and for four nights he's insufferable. I wept. Don't write that down.",
        "look up": "White Nights (short story)",
    },
    {
        "text": "The Posthumous Memoirs of Brás Cubas. The narrator is already dead, so he has nothing left to lose by being honest. It's the pettiest wise book I know.",
        "look up": "The Posthumous Memoirs of Brás Cubas",
    },
    {
        "text": "Chess Story, by Stefan Zweig. A prisoner has nothing but a stolen chess book, so he plays himself until his mind splits in two. You can read it in an evening. You'll think about it for longer.",
        "look up": "The Royal Game",
    },
    {
        "text": "Hunger, by Knut Hamsun. A starving writer with far too much pride walks around a city, arguing with himself. If you liked the man from underground, he has a cousin.",
        "look up": "Hunger (Hamsun novel)",
    },
    {
        "text": "The Master and Margarita. The devil visits Moscow with a very large cat, and the people are the scandalous ones. The cat is a menace. I respect the cat.",
        "look up": "The Master and Margarita",
    },
    {
        "text": "The Overcoat, by Gogol. A man saves up for one good coat. That's it, that's the story, and it will ruin your week. In a good way.",
        "look up": "The Overcoat",
    },
]
