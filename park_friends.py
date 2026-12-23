"""Who's in the park, what they talk about, and the facts they tell you.

To add a friend: add them to FRIENDS here, and draw them in park_map.py. Every fact
was checked first. "look up" is the name of its page on Wikipedia, so that you can
read more.
"""

FRIENDS = {
    "duck": {
        "name": "Invoice",
        "is": "a duck",
        "theme": "money",
        "chats": [
            "INVOICE: You owe me for the bread.\n"
            "ME: You threw the bread at me.\n"
            "INVOICE: Delivery.",
            "INVOICE: I've had an offer for the pond.\n"
            "ME: From who?\n"
            "INVOICE: From me. I turned it down. Insulting.",
            "ME: What's the tie for?\n"
            "INVOICE: Meetings.\n"
            "ME: With who?\n"
            "INVOICE: You're in one now. It's going badly.",
            "INVOICE: Fidget's been trading acorns.\n"
            "ME: For what?\n"
            "INVOICE: Bigger acorns. I've seen this before. It ends in tears, and "
            "squirrels.",
            "INVOICE: Between us? Presently has savings.\n"
            "ME: How much?\n"
            "INVOICE: One lettuce. Since spring. Hasn't touched it. That's discipline.",
            "INVOICE: You gave Pronto a flower on Monday.\n"
            "ME: It was a spare flower.\n"
            "INVOICE: And what did you get back?\n"
            "ME: A nod.\n"
            "INVOICE: That's a loss. You're smiling. That's a loss with a smile.",
        ],
        "facts": [
            {
                "text": "In 1902, the city of Hanoi paid people for every rat they "
                "killed. You only had to hand in the tail. So people cut off the "
                "tails, let the rats go to make more rats, and some even bred them. "
                "Be careful what you pay for. You'll get it.",
                "look up": "Great Hanoi Rat Massacre",
            },
            {
                "text": "On the island of Yap, money can be a stone disc too heavy to "
                "move. So it stays put, and everyone remembers whose it is. One sank "
                "in the sea on its way there. Nobody saw it again. It was still good "
                "money, because everyone agreed that it was. Now go and look at a "
                "banknote.",
                "look up": "Rai stones",
            },
            {
                "text": "If you can't tell a good used car from a bad one, you'll "
                "only pay a middling price. So people with good cars don't sell, and "
                "you're left with the bad ones. Three journals turned that idea down. "
                "Two said it was trivial. It won a Nobel prize in 2001.",
                "look up": "The Market for Lemons",
            },
            {
                "text": "The story goes that in 1637 tulips ruined the Netherlands. A "
                "historian went through the records, and found fewer than six traders "
                "in real trouble. Most of the tale goes back to one or two pieces of "
                "propaganda. So the bubble was real. The gossip was bigger.",
                "look up": "Tulip mania",
            },
            {
                "text": "Portugal could make both wine and cloth with less work than "
                "England. In 1817, David Ricardo showed that they should still trade. "
                "Each does what it's best at compared with its other jobs, and both "
                "end up with more. You don't have to be the best. You have to be the "
                "least bad at something.",
                "look up": "Comparative advantage",
            },
            {
                "text": "For most things, a higher price means fewer people want it. "
                "For some, it means more do, because the price is what you're showing "
                "off. They're named after Thorstein Veblen, who wrote about it in "
                "1899. I'm not saying anything about anybody's earrings.",
                "look up": "Veblen good",
            },
            {
                "text": "Since 1986, a magazine has compared the world's money by the "
                "price of one burger. It's the same burger everywhere, so if it costs "
                "far less in one place, that money may be too cheap. It began partly "
                "as a joke. Economists still use it.",
                "look up": "Big Mac Index",
            },
            {
                "text": "People said that a field shared by everyone always gets "
                "ruined. Elinor Ostrom went and looked. One village in the Swiss Alps "
                "has shared its meadow, with its own rules, since 1517. She won the "
                "Nobel prize in 2009. This pond has rules too. I wrote them.",
                "look up": "Tragedy of the commons",
            },
        ],
    },
    "giraffe": {
        "name": "Attic",
        "is": "a giraffe",
        "theme": "space",
        "chats": [
            "ATTIC: It's colder up here.\n"
            "ME: It's one park, Attic.\n"
            "ATTIC: It's two parks. You live in the lower one.",
            "ATTIC: I can see your house.\n"
            "ME: What's it doing?\n"
            "ATTIC: Being small. No offence. Everything's small.",
            "ME: Have you met anyone up there?\n"
            "ATTIC: A pigeon. We didn't click.\n"
            "ME: What happened?\n"
            "ATTIC: It sat on me during a difficult time.",
            "ATTIC: I saw Fidget take the last bun.\n"
            "ME: Fidget said it was Invoice.\n"
            "ATTIC: Invoice has no pockets. Think about it.",
            "ATTIC: Pronto asked about you.\n"
            "ME: What did Pronto say? Word for word. Slowly.\n"
            "ATTIC: \"Where's the elephant?\"\n"
            "ME: THE elephant.",
            "ME: Do you ever get lonely?\n"
            "ATTIC: Then I look up. There's a hundred billion of them, and they've "
            "all had a long day.\n"
            "ME: That's lovely.\n"
            "ATTIC: I practised it on the pigeon.",
        ],
        "facts": [
            {
                "text": "On Venus, one turn takes longer than one year. It goes round "
                "the Sun in 225 of our days, and takes 243 to spin once. It also "
                "spins the wrong way round. So if you're running late, be on Venus.",
                "look up": "Venus",
            },
            {
                "text": "In 1990 a spacecraft on its way out looked back, from 6 "
                "billion kilometres away, and took our picture. We're less than one "
                "dot of it. Everyone you've ever met is in there. So is Invoice, "
                "sadly.",
                "look up": "Pale Blue Dot",
            },
            {
                "text": "There are mirrors on the Moon. Astronauts left them, and we "
                "still bounce lasers off them. That's how we know that the Moon is "
                "moving away from us, by 3.8 centimetres a year. It isn't personal. "
                "I've asked.",
                "look up": "Lunar Laser Ranging experiments",
            },
            {
                "text": "Two scientists heard a hiss in their antenna that wouldn't "
                "stop. Pigeons were nesting in it, so they moved the pigeons and "
                "scrubbed it clean. The hiss stayed. It was the afterglow of the Big "
                "Bang. They got a Nobel prize. The pigeons got nothing.",
                "look up": "Discovery of cosmic microwave background radiation",
            },
            {
                "text": "The tallest volcano we know of is on Mars, two and a half "
                "times as high as Everest. But it's so wide, and slopes so gently, "
                "that if you stood on it you couldn't see all of it. You'd think you "
                "were on a hill. That's how most big things feel.",
                "look up": "Olympus Mons",
            },
            {
                "text": "At lunch in 1950, the physicist Enrico Fermi suddenly asked: "
                "where is everybody? There are so many stars, and it's all been here "
                "so long, that somebody should have dropped by. We still don't know. "
                "I keep the porch light on.",
                "look up": "Fermi paradox",
            },
            {
                "text": "When some big stars die, what's left is a ball about 20 "
                "kilometres wide, heavier than the whole Sun. A matchbox of it would "
                "weigh about 3 billion tonnes. Bend your knees.",
                "look up": "Neutron star",
            },
            {
                "text": "Near the middle of our galaxy there's a giant cloud with "
                "alcohol in it, and ethyl formate, which helps to give raspberries "
                "their taste. So somewhere out there, it's a very good party, and "
                "nobody came.",
                "look up": "Sagittarius B2",
            },
        ],
    },
    "cheetah": {
        "name": "Pronto",
        "is": "a cheetah",
        "theme": "the mind",
        "chats": [
            "PRONTO: You're out of breath.\n"
            "ME: I was running.\n"
            "PRONTO: You were walking. I watched you.\n"
            "ME: You watched me?",
            "PRONTO: Is that a new scarf?\n"
            "ME: This? This old thing? Yes. No. It's my scarf.\n"
            "PRONTO: It's nice.\n"
            "ME: I need to go and stand over there for a minute.",
            "ME: I got you a flower.\n"
            "PRONTO: You're holding a leaf.\n"
            "ME: I got you a leaf.\n"
            "PRONTO: I like leaves.",
            "PRONTO: People ask if I'm the one who delivers the post.\n"
            "ME: Captain Zuri?\n"
            "PRONTO: My cousin. Fast, but no small talk. I'm the one with "
            "conversation.",
            "ME: How fast can you run?\n"
            "PRONTO: Very.\n"
            "ME: Then why are you always on this bench?\n"
            "PRONTO: You walk past at four.",
            "PRONTO: Fidget says that you talk about me.\n"
            "ME: Fidget says a lot of things.\n"
            "PRONTO: Fidget did your voice.\n"
            "ME: Was it good?\n"
            "PRONTO: It was very fond.",
        ],
        "facts": [
            {
                "text": "Students had to walk into a room in an embarrassing T-shirt. "
                "They thought that about half the people would notice. It was about a "
                "quarter. Nobody's looking at you as much as you think. Apart from "
                "me. I saw the leaf.",
                "look up": "Spotlight effect",
            },
            {
                "text": "People were asked to count the passes in a basketball video. "
                "In the middle, somebody in a gorilla suit walked through. About half "
                "of them never saw it. You can look straight at something and miss "
                "it. Think about that on your way home, elephant.",
                "look up": "Inattentional blindness",
            },
            {
                "text": "In a famous study from 1974, men who had just crossed a "
                "scary bridge were more likely to call the woman they met at the end "
                "of it. The idea is that a fast heart can be mistaken for love. "
                "People still argue about it. How's your heart? It's a very low "
                "bridge.",
                "look up": "Misattribution of arousal",
            },
            {
                "text": "Somebody very clever spills a coffee, and people like them "
                "more. Somebody ordinary spills one, and they're liked a bit less. "
                "It's from 1966, and it was only students. But if you're good at "
                "something, you can drop a cup.",
                "look up": "Pratfall effect",
            },
            {
                "text": "A student once came to every class inside a big black bag, "
                "with only the feet showing. At first the others were hostile. Then "
                "curious. By the end, they were friends. We grow to like what we keep "
                "seeing. That's why I sit where people walk past.",
                "look up": "Mere-exposure effect",
            },
            {
                "text": "You learn a new word, and then it's everywhere. It was "
                "always there. You've only started to notice. A man wrote to his "
                "newspaper about it in 1994. Tell me tomorrow how many cheetahs you "
                "saw.",
                "look up": "Frequency illusion",
            },
            {
                "text": "In 1978, researchers compared 22 people who had won the "
                "lottery with people who hadn't. The winners weren't much happier. It "
                "was a small study, but the idea stuck: we get used to nearly "
                "everything. So notice the bench now, while it's still a good bench.",
                "look up": "Hedonic treadmill",
            },
            {
                "text": "People held a hand in painfully cold water for a minute. "
                "Then they did it again, plus 30 seconds that were slightly less "
                "cold. Asked which to repeat, most chose the longer one. We remember "
                "the worst part and the end. So end things nicely. Goodbye. See? "
                "Nicely.",
                "look up": "Peak–end rule",
            },
        ],
    },
    "tortoise": {
        "name": "Presently",
        "is": "a tortoise",
        "theme": "the Earth",
        "chats": [
            "PRESENTLY: Good morning.\n"
            "ME: It's the evening.\n"
            "PRESENTLY: I started this morning.",
            "PRESENTLY: I had a disagreement with a snail.\n"
            "ME: When?\n"
            "PRESENTLY: It's still going. It's my turn to speak on Thursday.",
            "ME: What's the secret to a long life?\n"
            "PRESENTLY: Don't die.\n"
            "ME: That's it?\n"
            "PRESENTLY: And lettuce.",
            "PRESENTLY: Everybody asks me for gossip. I don't gossip.\n"
            "ME: Good for you.\n"
            "PRESENTLY: Attic's scared of swans. You didn't hear it from me. You "
            "heard it slowly from me.",
            "PRESENTLY: You should tell Pronto.\n"
            "ME: Tell Pronto what?\n"
            "PRESENTLY: I'm old, not asleep.\n"
            "ME: What if it goes wrong?\n"
            "PRESENTLY: Then you'll have a story. I've got nineteen.",
            "ME: Do you want to go on the slide?\n"
            "PRESENTLY: I'm on my way to it.\n"
            "ME: Since when?\n"
            "PRESENTLY: Since they built it.",
        ],
        "facts": [
            {
                "text": "The oldest land animal we know of is a tortoise called "
                "Jonathan, on the island of Saint Helena. He hatched around 1832. "
                "That's before the postage stamp. People said online that he'd died, "
                "in April 2026. It was a hoax. I expect he was eating.",
                "look up": "Jonathan (tortoise)",
            },
            {
                "text": "Every year, the air breathes. Plants pull carbon dioxide in "
                "when they grow in spring, and let it go in autumn. Somebody has "
                "measured it on a volcano in Hawaii since 1958, so we can see the "
                "breathing. We can also see the line climb every single year.",
                "look up": "Keeling Curve",
            },
            {
                "text": "In California there's a bristlecone pine called Methuselah. "
                "It's somewhere around 4,700 or 4,800 years old, so it was a young "
                "tree when the Great Pyramid went up. The rangers wouldn't say which "
                "tree it is. Then somebody told everybody, in 2021. There's always "
                "one.",
                "look up": "Methuselah (pine tree)",
            },
            {
                "text": "The Arctic tern flies from the top of the world to the "
                "bottom and back, every year. Some of them do about 70,000 "
                "kilometres. They get two summers, and more daylight than any other "
                "animal. I went to the pond once. It was fine.",
                "look up": "Arctic tern",
            },
            {
                "text": "There's a small jellyfish that can turn back into its "
                "younger self when it's hurt or old, and grow up again. In theory it "
                "could go on for ever. In practice, something eats it. That's most "
                "plans, really.",
                "look up": "Turritopsis dohrnii",
            },
            {
                "text": "Greenland sharks live for at least 272 years, and perhaps "
                "far longer. They're about 150 before they're grown up. So whatever "
                "you think you should have done by now: you're early.",
                "look up": "Greenland shark",
            },
            {
                "text": "There's a continent that most people have never heard of. "
                "It's called Zealandia, it's nearly 5 million square kilometres, and "
                "94 percent of it is under the sea. New Zealand is the bit that "
                "sticks out. You can hide a lot by lying low.",
                "look up": "Zealandia",
            },
            {
                "text": "Tardigrades are half a millimetre long, and people call them "
                "water bears. In 2007 some were dried out and left in open space for "
                "ten days. The emptiness didn't bother them. The bare sunlight got "
                "nearly all of them. Even the toughest need shade.",
                "look up": "Tardigrade",
            },
        ],
    },
    "monkey": {
        "name": "Fidget",
        "is": "a monkey",
        "theme": "machines",
        "chats": [
            "FIDGET: Look, no hands!\n"
            "ME: You're using your hands.\n"
            "FIDGET: Look, hands!",
            "FIDGET: I fixed your umbrella.\n"
            "ME: It wasn't broken.\n"
            "FIDGET: It's a radio now.\n"
            "ME: Does it play anything?\n"
            "FIDGET: Rain.",
            "ME: Did you take the last bun?\n"
            "FIDGET: Which bun?\n"
            "ME: There's icing on your ear.\n"
            "FIDGET: Which ear?",
            "FIDGET: I've made a machine that says sorry for me.\n"
            "ME: Does it mean it?\n"
            "FIDGET: No, but it's very fast.",
            "FIDGET: Say something, I'll do your voice.\n"
            "ME: Please don't.\n"
            "FIDGET: \"Please don't. Have you seen Pronto? No reason.\"\n"
            "ME: I don't sound like that.\n"
            "FIDGET: \"I don't sound like that.\"",
            "FIDGET: Invoice wants to charge for the swing.\n"
            "ME: How much?\n"
            "FIDGET: By the swing. There AND back. I've started a petition. It's just "
            "my name, a lot.",
        ],
        "facts": [
            {
                "text": "They say that monkeys with a typewriter would write "
                "Shakespeare in the end. In 2002 somebody gave a keyboard to six real "
                "ones in a zoo. They wrote five pages, mostly the letter S. One hit "
                "it with a stone. I know them. They stand by it.",
                "look up": "Infinite monkey theorem",
            },
            {
                "text": "When their code won't work, programmers explain it out loud "
                "to a rubber duck, line by line. Halfway through, they hear the "
                "mistake. The duck does nothing. Don't tell Invoice. There'd be a "
                "bill.",
                "look up": "Rubber duck debugging",
            },
            {
                "text": "In 1950 Alan Turing thought that \"can machines think?\" was "
                "too vague. So he made it a game: you write to a person and a "
                "machine, and try to tell which is which. If you can't, what were you "
                "so sure about? I play it with Presently.",
                "look up": "Turing test",
            },
            {
                "text": "In 1947 a huge computer broke, and they found a moth in it. "
                "They taped it into the log book and wrote: \"First actual case of "
                "bug being found.\" It was a joke, because engineers had been saying "
                "\"bug\" for about seventy years.",
                "look up": "Software bug",
            },
            {
                "text": "Ada Lovelace published a program in 1843, for a machine that "
                "was never finished. She also saw that it needn't stop at sums. If "
                "music could be put into rules, she said, it might compose. She got "
                "there a hundred years before the computers did.",
                "look up": "Ada Lovelace",
            },
            {
                "text": "In 1991 some scientists in Cambridge kept walking to the "
                "coffee pot and finding it empty. So they pointed a camera at it. Two "
                "years later it was on the web: the first webcam. All that genius, to "
                "save a walk. That's my kind of genius.",
                "look up": "Trojan Room coffee pot",
            },
            {
                "text": "In 2016 a machine called AlphaGo made a move so odd that it "
                "gave it a 1 in 10,000 chance of coming from a person. It won. Two "
                "games later Lee Sedol, a person, made his own 1 in 10,000 move. And "
                "he won that one.",
                "look up": "AlphaGo versus Lee Sedol",
            },
            {
                "text": "A horse called Hans could do sums, tapping out the answer "
                "with his hoof. In 1907 it turned out that he was reading tiny signs "
                "from the person asking, who had no idea. Clever AI does this too: "
                "the right answer, for the wrong reason.",
                "look up": "Clever Hans",
            },
        ],
    },
}

# Things to do in the park: their names, and what he says while he does them
THINGS_TO_DO = {
    "bench": {
        "name": "The bench",
        "button": "Bench",
        "text": "Pronto's on the other half. We're not talking. It's not that kind of "
        "not talking. It's the good kind.\n\n"
        "I've got a leaf in my pocket, in case it comes up.",
    },
    "swing": {
        "name": "The swing",
        "button": "Swing",
        "text": "Higher. Not that high. This high.\n\n"
        "If you close your eyes at the top, you weigh nothing. I've been told that I "
        "weigh something. Not at the top, I don't.",
    },
    "slide": {
        "name": "The slide",
        "button": "Slide",
        "text": "Up the ladder. This is the serious part. You don't rush a ladder.\n\n"
        "And then, for about a second, I'm the fastest thing in this park. Pronto "
        "says that's very sweet.",
    },
    "gym": {
        "name": "The jungle gym",
        "button": "Gym",
        "text": "I'm at the top. I climbed it. An elephant climbed a thing.\n\n"
        "I haven't got a plan for the next part. Fidget says to let go. Fidget always "
        "says to let go.",
    },
    "bicycle": {
        "name": "The bicycle",
        "button": "Bicycle",
        "text": "Look at me! Look how fast I'm going! It's downhill! It isn't "
        "downhill! That's just me!\n\n"
        "There's a bell. I've decided against the bell. The bell is for emergencies, "
        "and for joy.",
    },
}
