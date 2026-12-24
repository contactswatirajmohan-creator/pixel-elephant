"""For every fact in the park: something to guess first, and the point of it in one line.

The names are the same as "look up" in park_friends.py. Each one has a question, two
answers with the right one first, and the point. The answers get mixed before you see
them. Nothing here says more than the fact itself does, because that's what was checked.
"""

CARDS = {
    # Money
    "Great Hanoi Rat Massacre": (
        "Hanoi paid people for every rat tail they handed in. What happened?",
        ("People bred more rats", "The rats were gone in a year"),
        "If you pay for the wrong thing, you get more of the wrong thing.",
    ),
    "Rai stones": (
        "On Yap, a stone coin sank in the sea. Was it still worth something?",
        ("Yes, everyone agreed it was", "No, it was lost for good"),
        "Money works because we all agree that it does, not because of what it's made of.",
    ),
    "The Market for Lemons": (
        "You can't tell good used cars from bad ones. Which ones end up for sale?",
        ("Mostly the bad ones", "Mostly the good ones"),
        "When buyers can't check the quality, good sellers leave and bad ones stay.",
    ),
    "Tulip mania": (
        "In 1637 the price of tulips crashed. Did it ruin the Netherlands?",
        ("No, very few people", "Yes, the whole country"),
        "The tulip bubble was real, but the ruin was mostly a good story.",
    ),
    "Comparative advantage": (
        "One country is better at making everything. Should it still trade?",
        ("Yes, both end up with more", "No, it only loses by it"),
        "Do what you're best at compared with your other jobs, and trade for the rest.",
    ),
    "Veblen good": (
        "Can a higher price make more people want something?",
        ("Yes, if it's for showing off", "No, never"),
        "Some things sell because they're expensive. The price is what you're showing.",
    ),
    "Big Mac Index": (
        "What can the price of the same burger in every country tell you?",
        ("If a currency is too cheap", "Who eats the most burgers"),
        "Compare one identical thing everywhere, and you see what money is really worth.",
    ),
    "Tragedy of the commons": (
        "A field belongs to everyone. Does it always get ruined?",
        ("No, not with good rules", "Yes, in the end"),
        "People can share things well, for centuries, if they make their own rules.",
    ),
    # Space
    "Venus": (
        "On Venus, which one takes longer?",
        ("A day: one turn", "A year: once round the Sun"),
        "Venus turns so slowly that one turn takes longer than its whole year.",
    ),
    "Pale Blue Dot": (
        "From 6 billion kilometres away, how big is the Earth in a photo?",
        ("Less than one dot", "About as big as a coin"),
        "From far enough away, everything we know is smaller than one dot.",
    ),
    "Lunar Laser Ranging experiments": (
        "Is the Moon coming closer, or moving away?",
        ("Moving away", "Coming closer"),
        "The Moon moves 3.8 centimetres away each year. Mirrors up there let us measure.",
    ),
    "Discovery of cosmic microwave background radiation": (
        "Two scientists had a hiss in their antenna. What was it?",
        ("The afterglow of the Big Bang", "Pigeons"),
        "The Big Bang left a faint glow all over the sky, and it was found by accident.",
    ),
    "Olympus Mons": (
        "You're standing on the tallest volcano we know. Can you see all of it?",
        ("No, it's too wide", "Yes, that's the best view"),
        "The tallest volcano is on Mars: 2.5 times Everest, but wide and very gentle.",
    ),
    "Fermi paradox": (
        "There are so many stars. Have we heard from anybody?",
        ("No, and we don't know why", "Yes, once, in 1950"),
        "With so many stars, somebody should be out there. We don't know why it's quiet.",
    ),
    "Neutron star": (
        "What would a matchbox full of neutron star weigh?",
        ("About 3 billion tonnes", "About 3 tonnes"),
        "A dead star can be heavier than the Sun, and only as wide as a city.",
    ),
    "Sagittarius B2": (
        "What's in a giant cloud near the middle of our galaxy?",
        ("Alcohol", "Salt water"),
        "Things we know from the kitchen, such as alcohol, also float about in space.",
    ),
    # The mind
    "Spotlight effect": (
        "You wear an embarrassing T-shirt. How many people in the room notice?",
        ("About a quarter", "Nearly everybody"),
        "People notice you about half as much as you think they do.",
    ),
    "Inattentional blindness": (
        "You're counting passes in a video, and a gorilla walks through. Seen it?",
        ("Half of people don't", "Everybody does"),
        "If you're busy looking for one thing, you can miss something huge.",
    ),
    "Misattribution of arousal": (
        "Your heart's beating fast after a scary bridge. What might you take it for?",
        ("Love", "Hunger"),
        "We can mistake one feeling for another. People still argue about this study.",
    ),
    "Pratfall effect": (
        "Somebody very clever spills their coffee. Do people like them more, or less?",
        ("More", "Less"),
        "If people already think you're good, a small mistake makes them like you more.",
    ),
    "Mere-exposure effect": (
        "A student sat in class inside a black bag. How did the others end up?",
        ("Friendly", "Hostile"),
        "We start to like things, and people, only because we see them often.",
    ),
    "Frequency illusion": (
        "You learn a new word, and suddenly it's everywhere. Why?",
        ("You only notice it now", "More people are using it"),
        "It was always there. Learning about a thing makes you notice it.",
    ),
    "Hedonic treadmill": (
        "How much happier were lottery winners than other people?",
        ("Not much", "A lot"),
        "We get used to nearly everything, good things as well. So notice them now.",
    ),
    "Peak–end rule": (
        "A minute in painful cold, or that and 30 seconds a bit less cold. Which again?",
        ("Most chose the longer one", "Most chose the shorter one"),
        "We remember the worst moment and the ending, and not how long it took.",
    ),
    # The Earth
    "Jonathan (tortoise)": (
        "When did the oldest land animal we know of hatch?",
        ("Around 1832", "Around 1932"),
        "Jonathan the tortoise is older than the postage stamp.",
    ),
    "Keeling Curve": (
        "The amount of carbon dioxide in the air goes up and down every year. Why?",
        ("Plants grow, then rest", "Volcanoes"),
        "Plants make the air breathe each year, but the line itself keeps going up.",
    ),
    "Methuselah (pine tree)": (
        "Which is older: a certain pine in California, or the Great Pyramid?",
        ("The pine", "The pyramid"),
        "One living tree is about 4,800 years old. It's older than the Great Pyramid.",
    ),
    "Arctic tern": (
        "Which animal sees the most daylight?",
        ("A bird that flies pole to pole", "A lizard in the desert"),
        "Arctic terns fly from one end of the Earth to the other, so they get two summers.",
    ),
    "Turritopsis dohrnii": (
        "Is there an animal that can turn young again?",
        ("Yes, a small jellyfish", "No, none"),
        "One jellyfish can start its life over. It could go on for ever, but it gets eaten.",
    ),
    "Greenland shark": (
        "How old is a Greenland shark when it's grown up?",
        ("About 150", "About 15"),
        "Greenland sharks live at least 272 years, longer than any plan you've got.",
    ),
    "Zealandia": (
        "Is there a continent that's nearly all under the sea?",
        ("Yes, near New Zealand", "No, that's a legend"),
        "New Zealand is most of what's dry of a continent that's 94 percent under water.",
    ),
    "Tardigrade": (
        "Tiny water bears spent ten days in open space. What killed nearly all of them?",
        ("The bare sunlight", "The emptiness"),
        "Tardigrades can live through empty space. It's the bare sunlight that gets them.",
    ),
    # Machines
    "Infinite monkey theorem": (
        "Six real monkeys got a keyboard. What did they mostly write?",
        ("The letter S", "Short words"),
        "\"In the end\" means for ever. Real monkeys wrote five pages of nearly nothing.",
    ),
    "Rubber duck debugging": (
        "Why do programmers explain their code to a rubber duck?",
        ("They hear their own mistake", "It's good luck"),
        "Explain a problem out loud, step by step, and you often find the mistake yourself.",
    ),
    "Turing test": (
        "Alan Turing swapped \"can machines think?\" for something else. What?",
        ("A game of guessing who's who", "A chess match"),
        "If you can't tell a machine from a person by talking, what's the difference?",
    ),
    "Software bug": (
        "In 1947, what did they find inside a broken computer?",
        ("A moth", "A sandwich"),
        "Engineers said \"bug\" long before computers. The moth only made it a better joke.",
    ),
    "Ada Lovelace": (
        "When did Ada Lovelace publish a program for a computing machine?",
        ("1843", "1943"),
        "Ada Lovelace saw what computers could do about 100 years before they existed.",
    ),
    "Trojan Room coffee pot": (
        "What was the first webcam pointed at?",
        ("A coffee pot", "A street"),
        "The first webcam was there to save some scientists a walk to an empty coffee pot.",
    ),
    "AlphaGo versus Lee Sedol": (
        "A machine made a move that hardly any person would. Did Lee Sedol ever beat it?",
        ("Yes, once, his own way", "No, not one game"),
        "The machine surprised everybody. Two games later, a person surprised the machine.",
    ),
    "Clever Hans": (
        "How did Hans the horse get his sums right?",
        ("He read tiny signs from people", "He could count"),
        "A right answer doesn't prove that somebody, or an AI, understands the question.",
    ),
    # History
    "Complaint tablet to Ea-nāṣir": (
        "What's the oldest written complaint we know of about?",
        ("Bad copper", "Noisy neighbours"),
        "People were writing angry letters to shops nearly 4,000 years ago.",
    ),
    "Cleopatra": (
        "Cleopatra lived closer in time to which one?",
        ("The Moon landing", "The Great Pyramid being built"),
        "Ancient Egypt lasted so long that the pyramids were ancient to Cleopatra too.",
    ),
    "University of Oxford": (
        "Which came first: teaching at Oxford, or the Aztecs' great city?",
        ("Oxford", "The Aztecs' city"),
        "Oxford is older than the Aztec empire. Things we file apart often overlap.",
    ),
    "Emu War": (
        "In 1932 Australia sent soldiers against 20,000 emus. Who went home first?",
        ("The soldiers", "The emus"),
        "Soldiers with machine guns couldn't beat a lot of birds that kept scattering.",
    ),
    "Antikythera mechanism": (
        "A machine with 30 gears shows where the Sun and Moon will be. How old is it?",
        ("About 2,000 years", "About 500 years"),
        "Somebody built a kind of computer 2,000 years ago, and then the skill was lost.",
    ),
    "Dancing plague of 1518": (
        "In 1518, people in Strasbourg couldn't stop dancing. What did the city think?",
        ("They should dance it out", "They should be locked up"),
        "Dozens of people danced and couldn't stop. To this day, nobody's sure why.",
    ),
    "Year Without a Summer": (
        "What did a volcano in Indonesia have to do with Frankenstein?",
        ("It ruined the summer", "Nothing at all"),
        "One volcano cooled the world, kept some friends indoors, and gave us Frankenstein.",
    ),
    "Voynich manuscript": (
        "Has anybody ever read the Voynich manuscript?",
        ("No, nobody", "Yes, in the war"),
        "There's a 600-year-old book that nobody can read, and it might be a joke.",
    ),
    # Words
    "R.U.R.": (
        "Where does the word \"robot\" come from?",
        ("A play", "A factory"),
        "\"Robot\" comes from a Czech word for forced work, in a play from 1920.",
    ),
    "Dord": (
        "How did the word \"dord\" get into a big dictionary?",
        ("By mistake", "From Latin"),
        "Even a dictionary can be wrong. \"Dord\" was a typing mistake for about five years.",
    ),
    "Mondegreen": (
        "What's a \"mondegreen\"?",
        ("A song you heard wrong", "A kind of green"),
        "There's a word for hearing a song wrong. It comes from a song somebody misheard.",
    ),
    "Nicaraguan Sign Language": (
        "Can children make a whole new language without a teacher?",
        ("Yes, it's happened", "No, never"),
        "Put children together with no shared language, and they'll make one, with grammar.",
    ),
    "Silbo Gomero": (
        "On La Gomera people whistle to each other across valleys. What is it?",
        ("Spanish, whistled", "A secret code"),
        "A whole language can be whistled, and it carries up to five kilometres.",
    ),
    "Linear B": (
        "After years, somebody finally read the clay tablets from Crete. What was on them?",
        ("Lists of sheep and grain", "Poems about the gods"),
        "Some of the oldest writing in Europe is lists of sheep. Somebody had to count.",
    ),
    "Bouba/kiki effect": (
        "One shape is round and one is spiky. Which one is called \"bouba\"?",
        ("The round one", "The spiky one"),
        "Some sounds seem to fit some shapes, for nearly everybody, in many languages.",
    ),
    "Buffalo buffalo Buffalo buffalo buffalo buffalo Buffalo buffalo": (
        "Can you make a real sentence with only the word \"buffalo\", eight times?",
        ("Yes", "No"),
        "\"Buffalo\" is an animal, a city, and a verb for bullying. So it makes a sentence.",
    ),
}
