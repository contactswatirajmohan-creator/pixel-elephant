"""What everything is and how it works, in his own words. Change these freely."""

import coins
from your_books import FOR_READING

HALF, MOST, ALL = [paid for _, paid in coins.HABITS]

# One line at the bottom of each page
IN_ONE_LINE = {
    "progress": "Progress: everything on one page. Click any line to open it.",
    "day": "Day: click any day, and I'll walk there. A day with no tasks is fine.",
    "chain": "All your goals: life, year, month, week, day. Each helps one above it.",
    "fresh": "Start fresh: your goals go in the drawer, and you can bring them back.",
    "big": "The year: up to eight goals. Cut pieces off them for each month.",
    "goals": "This month: up to four goals. Each one can help a goal for the year.",
    "calendar": "Calendar: look back at this month, or plan a later one.",
    "look back": "Looking back: every tick helps a day grow. Click one to see inside.",
    "one week": "One week: every habit, every day. Click a habit to tick it for today.",
    "one day": "One day: what you did, and when. He only knows what you tick.",
    "month": "Calendar: goals for later. Each one waits until its month comes.",
    "habits": "Habits: for any day. Up to eight. Rename one, and its ticks stay.",
    "week": "This week: the few goals that matter now. Finish them all, and I travel.",
    "luck": "Luck: small brave things, and the good things that came later.",
    "letters": "Letters: one from me every day. One from you, whenever you like.",
    "shops": "The shops: coins come from things you finish. They never go away.",
    "presents": "His home: click \"Go inside\". There's a gift for you every week.",
    "books": "Your books: finish one, add it, and I'll tell you a story in return.",
    "talk": "His books: read one too, and he'd love to know what you thought.",
    "why": "Your note stays with the present, on this computer.",
    "him": "Him: my own life. It carries on, whatever you tick.",
    "world": "World: finish your day to earn lanterns. Lanterns open new places.",
    "life": "Life goals: the top of the tree, and the notes on the wall by his bed.",
    "outside": "Outside his door: the shops, and then the park, over the bridge.",
    "park": "The park: talk to a friend, and get a fact. One new one each, every day.",
    "home": "Inside: everything you gave him, and everything he found.",
    "about": "About: how it all works. No exam.",
}

HOW_COINS_WORK = "How coins are earned"
LANTERNS = "What lanterns are for"

# Each section of the About page: its name, and what he says
SECTIONS = [
    (
        "What this is",
        "I'm an elephant, and I live on your desktop. You look after your days, and I "
        "go exploring because of it.\n\n"
        "Double click me for today's list. Right click me for everything else. If you "
        "can't find me, use my icon in the Dock.\n\n"
        "\"Send him to bed\" tucks me in until morning. Tap me, and I'm up.\n\n"
        "I nap, and I tease, and I'm never ill or cross with you. There are no "
        "streaks to break. A quiet week is only a quiet week. I'll put the kettle on.",
    ),
    (
        "Goals, from big to small",
        "Click \"Goals\" to see all of them on one tree.\n\n"
        "1 LIFE: what you want, one day. Also the notes on my wall.\n"
        "2 YEAR: up to eight goals.\n"
        "3 MONTH: up to four.\n"
        "4 WEEK: up to seven.\n"
        "5 DAY: tasks and habits.\n\n"
        "Each one can help something bigger. Click + beside a goal to add something "
        "smaller under it. Click its name to change it.\n\n"
        "If something has a time, write it at the end: \"call the bank 3pm\". I'll "
        "tell you when it's time, once.\n\n"
        "\"Put away\" keeps a thing safe. \"Start fresh\" puts away all of them.",
    ),
    (
        "What belongs to what",
        "When you add something, I ask what it's for. You can pick anything bigger, up "
        "to three, or none. A task can go straight to a life goal. Some things are "
        "only for you.\n\n"
        "If the bigger goal isn't there yet, write it in the box, and I'll add it.\n\n"
        "Finish something, and the bars move for everything above it. A habit doesn't "
        "move a bar, because it's never finished. It's only listed there.\n\n"
        "To change it, click the name on the tree, or \"what for?\" on Day.",
    ),
    (
        "The pictures of your days",
        "Tick your habits, and the day evolves. There's a new picture for every 20%, "
        "and a new story every month. \"Legend\" has the real names and facts.\n\n"
        "Click any of them to see that day: what you did, and at what time. I only "
        "know what you tick. I never look at your screen.\n\n"
        "THIS MONTH, then \"Calendar\", then this month: every week in a row, with "
        "what you finished for your goals. Click its date to open it.\n\n"
        "A dot is a day that hasn't come yet, or one from before we met.\n\n"
        "Forgot to tick something yesterday? Open yesterday, and tick it there.",
    ),
    (
        "The calendar",
        "For the things that aren't for now. Open \"Calendar\" from This month, pick "
        "January, and write down what you want from it.\n\n"
        "Each month holds up to four goals. They wait quietly. When the month comes, "
        "they walk onto your map by themselves.\n\n"
        "If this month gets too full, open a goal, click \"Edit\" and then \"Later\". "
        "It moves to the next month with room, and keeps all its steps. That isn't "
        "failing. That's a calendar.",
    ),
    (
        "Breaking down a year",
        "Open a goal for the year and click \"Help me break it down\". I'll suggest "
        "pieces that fit in a month, and then a few first steps.\n\n"
        "I'm not a clever computer. I look for a word that I know, I guess what kind "
        "of goal it is, and I offer ideas that somebody wrote for that kind. If I've "
        "guessed wrong, change the kind.\n\n"
        "Take what helps, and put it in your own words.",
    ),
    (
        "The map and the fog",
        "The road is your month. Each goal is a place on it, and each stone is a "
        "step.\n\n"
        "Finish a step, and I walk there. The fog lifts behind me and it doesn't come "
        "back. Reach the goal, and there's a flag.\n\n"
        "Doors in the sky are brave things that you did this month. And the Moon "
        "turns a little with each clue. Please don't click it.",
    ),
    (
        "Habits",
        "Your habits are on today's list. Double click me to see it, and tick what "
        "you did.\n\n"
        "Every third tick turns up a clue in the story. Do most of them on five days "
        "of a week, and it's a really good week.\n\n"
        "A task is for one day, and a habit is for every day. On the Day page, tasks "
        "are on the left and habits are on the right. Add either one there. "
        "\"Change or put away\" is for the words, and the old ticks come along.\n\n"
        "My day ends at three in the morning, so a late night still counts.",
    ),
    (
        LANTERNS,
        "There are eight places in my world, and at first only one has the lights on. "
        "Each lantern you earn lights the way. Enough of them, and a new place opens: "
        "somebody new, and a story you haven't read.\n\n"
        "Finish all your tasks for a day: 2 lanterns.\n"
        "Tick most of your habits (3 of 4): 1 lantern.\n\n"
        "So the most is 3 a day. You never spend them, and you never lose one. A day "
        "with no tasks costs nothing.\n\n"
        "COINS are different. You spend those, in the shops.\n"
        "THE FOG on Progress is different too. That's this month's goals. Every step "
        "and every trip clears a bit of it.",
    ),
    (
        "Trips",
        "A really good week sends me on a trip. There are two ways to have one:\n\n"
        "1. Finish everything you planned for the week.\n"
        "2. Do most of your habits, on five different days.\n\n"
        "One is enough. I pack a bag, leave a sign, and I'm gone for about an hour. "
        "One trip a week. My first one was short. I was nervous.\n\n"
        "You don't have to wait for me. I come home by myself, with something for "
        "you.",
    ),
    (
        "Souvenirs",
        "They're presents, from me to you. I bring one home from every trip and put "
        "it on the shelf in my home.\n\n"
        "Each one comes from a place in the story, so it might mean something later. "
        "I'm not saying which.\n\n"
        "Each one says what you did that week to earn it, and has a little note from "
        "me. That's the real present. In a year you'll have a shelf full of proof.\n\n"
        "Click one to hear where I found it.",
    ),
    (
        HOW_COINS_WORK,
        "HABITS, by how much of the day's list you did:\n"
        "  under half     0\n"
        f"  half           {HALF}\n"
        f"  three quarters {MOST}\n"
        f"  all of them    {ALL}\n"
        "  Three habits or eight, it's the same.\n"
        f"A TASK FOR ONE DAY  {coins.TASK}, for the first {coins.TASKS_A_DAY} a day\n"
        f"A STEP OF A GOAL    {coins.STEP}\n"
        f"TODAY'S BRAVE THING {coins.BRAVE_THING}\n"
        f"A FRIEND'S FACT     {coins.TALK}, for the first {coins.TALKS_A_DAY} a day\n"
        f"A GOAL FOR THE WEEK {coins.WEEK_GOAL}\n"
        f"ALL OF THE WEEK     {coins.WEEK} extra\n"
        f"A BOOK YOU FINISHED {FOR_READING}\n"
        f"A GOAL FOR A MONTH  {coins.GOAL}\n\n"
        "Each thing pays once. Coins you've earned are yours for good.",
    ),
    (
        "Coins and gifts",
        "Finish something, and you earn coins. They're never taken away, and a bad "
        "week costs nothing.\n\n"
        "Click your coins at the top to go to the shops. I'll wear a hat, eat a bun, "
        "or put a plant in the hall. The jewels cost a lot. That's the point of them. "
        "If it was a big day, write me a note about why.\n\n"
        "Click \"Home\", then \"Go inside\", to see everything you've given me. Click "
        "a thing in the picture to hear about it.\n\n"
        "On Sundays, around four, I have a small present for you. It's not a prize. "
        "You get it whatever kind of week it was.",
    ),
    (
        "The park",
        "It's past the shops, over the bridge. \"See it from above\" shows you all of "
        "it, and I walk to wherever you click. Click twice to skip the walk.\n\n"
        "Click a friend, and ask for a fact. First you guess, then you get the fact, "
        "with the point of it in the yellow box. One new fact each a day. The "
        f"first {coins.TALKS_A_DAY} facts a day pay a coin each.\n\n"
        "Every fact was checked. \"Read more about it\" opens its page on Wikipedia. "
        "\"Keep it\" puts it in the treasure chest, as a card to test yourself "
        "with.\n\n"
        "There's a bench, a swing, a slide, a jungle gym and a bicycle. They pay "
        "nothing. That's what makes them good.",
    ),
    (
        "Your books",
        "The two top shelves in my home are yours. They start empty. When you finish a "
        "book, add it, and write down what you thought. It saves as you type.\n\n"
        "It gets its own place on the shelf. Click it, any time, to find out what you "
        "thought back then. You can change your notes whenever you like.\n\n"
        f"Every book pays {FOR_READING} coins, and a story: you've read one, so I tell "
        "you one. "
        "The shelf has room for the last sixteen. The list has them all.\n\n"
        "Didn't finish it? You don't have to. I won't ask.",
    ),
    (
        "The story",
        "Somebody is stealing days. They take the ones that nobody will miss. I'm "
        "trying to find out who, and you're helping:\n\n"
        "A step from your goals turns up a scene.\n"
        "Every third habit turns up a clue.\n"
        "A goal you reach turns up a letter.\n\n"
        "A page you've found is yours. Nothing is ever taken back, and if you're away "
        "for a while, the story waits.",
    ),
    (
        "Luck",
        "Once a day, there's a small brave thing on your list. Do it, and a door "
        "opens.\n\n"
        "\"Flip through ideas\" is a box of cards. Some go with your goals, and "
        "those come first. Put one on today, or in your week.\n\n"
        "When something good happens, write it down on the Luck page. I'll show you "
        "which doors you'd opened before it.\n\n"
        "I can't promise you luck. I only count the doors.",
    ),
    (
        "Letters",
        "I write to you every day: secrets, theories, and one real mystery that you "
        "can look up. On Sundays I tell you the whole story so far. A letter stays "
        "unread until you open it.\n\n"
        "Each letter ends with a real headline from the BBC, and a question to see if "
        "you've read the news. Nobody's counting. I'm counting a bit.\n\n"
        "You can write to me too. Three good things, or whatever's on your mind. It "
        "saves as you type, and it stays on this computer.\n\n"
        "I can't really understand a letter. I can keep it, and I might repeat one of "
        "your good things back to you.",
    ),
    (
        "Him",
        "That's me. I take a pottery class. I'm in a choir. There's a situation with "
        "a snail upstairs.\n\n"
        "Something happens to me most days, whatever you've ticked. You don't have to "
        "earn it. That's how friends work.\n\n"
        "I take Sundays off.",
    ),
    (
        "The news",
        "Ten headlines from the BBC, once a day, each with a line about it. Then it "
        "stops. There's no more to scroll. That's my favourite thing about it.\n\n"
        "Click a headline to read the whole story in your browser.\n\n"
        "I keep every page. \"< day before\" takes you back, or open that day on the "
        "Day page.",
    ),
    (
        "Sit with me",
        "For when you have to get something done, and you'd like some company.\n\n"
        "Open today's list and choose \"Sit with me\". Pick how long. I'll get my own "
        "paperwork out, and I won't say anything until we're finished.",
    ),
    (
        "What I know about you",
        "Only what you've told me. It's kept in ordinary files on this computer. "
        "Nothing you write is sent anywhere, and there's no account.\n\n"
        "The only thing I fetch from the internet is the news.\n\n"
        "Every day I keep a copy of your goals, habits, books and letters, next to the "
        "originals, for fourteen days. I'm an elephant. Forgetting "
        "isn't really an option.",
    ),
]
