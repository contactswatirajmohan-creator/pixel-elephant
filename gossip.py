"""How he tells you the news, as if he has just heard it over a fence.

He can't rewrite a headline: nobody has read it before the BBC writes it. So these
openers were written ahead of time, and he picks one that suits the subject. They
only ever talk about him, and never say anything about the people in the story.
The BBC's own headline is always right under it.

Sad news gets a plain line, and there's no joke next to it.
"""

import random
import re

# Two lists that stop the gossip. Better too many words than too few.
# SAD is where people get hurt, and it gets a plain voice. TOUCHY is crime, politics,
# war zones, and anybody's faith: he can be curious about those, but he can't be silly.
# STARTS are the starts of words, so "kill" also finds "killed" and "killing".
# WORDS are whole words, because "warm" isn't "war" and a planet isn't a plane.
SAD_STARTS = """
    abduct abus accident aftershock airstrike ambush amputat apartheid arson
    assassin assault atrocit attack attempted autops avalanche behead beloved
    bereave bereft besieg blast blaze bleed blockade bomb brutal bullet buried burn
    burst cancer captiv captor captur casualt catastroph ceasefire chemical child
    cholera civilian clash collaps comatose condolen conflict corps crash crush
    cyclone danger dead death derail despair destr devastat died dies disappear
    disaster disease displac drone drought drown dying dysentery earthquake ebola
    emergenc epidemic evacu execut explo extrem famil famin farewell fatal fear
    femicide fighting fire fled flood force funeral gang gaza genocid grenade grief
    griev guerrilla gunm harass hate heatwave hijack holocaust homeless homicid
    hospital hostage hunger hurricane hurt illness injur innocent insurgen invad
    invas kidnap kill knife landslide malaria manslaughter martyr massacre measles
    memorial missile missing mourn mudslide murder obituar offensive orphan outbreak
    overdose paralys paramedic passed passenger perish persecut plague plunge poison
    polio quake ransom rape rapist rebel remains rescu riot rocket rubble ruins
    shark shell shoot shot siege sinking slain slaughter slave smuggl sniper soldier
    stabb starv storm stroke suffer suicid surviv tank tear terror tornado torture
    toxic tragedy tragic trapped trauma tribute troop tsunami typhoon victim vigil
    violen volcan warcrime warplane wars wartime weapon widow wildfire wound wreck
""".split()
SAD_WORDS = """
    blood bodies body charged die falls grave graves passes rip scar scars stab
    stabs war
""".split()
TOUCHY_STARTS = """
    accus allege antisemit arrest asylum banned border bribe climate condemn convict
    corrupt crackdown crime criminal crisis curfew custody defence defense deport
    detain detention dissident domestic drug escap evict exile fraud guilty hamas
    hezbollah hizb immigra impeach islam israel jail jihad journalist jury kurd
    laundering lawsuit loses lost migrant milit muslim navalny nuclear opposition
    palestin pandemic peace police poverty pregnan prison prosecut protest racis
    raid refugee repress resign robb russia sabotag sanction scam scandal sentenc
    sewage spies strike sued suspect syria taliban threat trafficking treason trial
    ukrain unrest vaccine virus warn yemen
""".split()
TOUCHY_WORDS = """
    aid ban charged charges coup coups court courts cult cults fell flee fleeing gun
    ill jew plane planes sex spy sue
""".split()

SAD_LINES = [
    "This one's serious. I'd read it slowly.",
    "No jokes on this one. It matters.",
    "This one is worth your full attention.",
    "I sat down for this one.",
    "A heavy one. You can take your time.",
    "This is real life for somebody today.",
    "I'd want to know about this one.",
    "This one deserves a proper read.",
    "I read this one twice.",
    "Not gossip, this one. Still worth knowing.",
]

# For touchy news, and anything that fits no subject below
CURIOUS_LINES = [
    "Have you heard about this one?",
    "People will bring this up. Be ready.",
    "I have questions about this one. Several.",
    "I only know the start of this one.",
    "There's more to this one. I can feel it.",
    "Read this, and then tell me what you think.",
    "I'd like your opinion on this one.",
    "This one wasn't on my list for today.",
    "You'll want to know how this one goes.",
    "Somebody will ask you about this one.",
    "I stopped halfway to come and get you.",
    "I had to put my tea down for this one.",
    "Nobody's told me how this one ends.",
]

# A subject, whole words that give it away, and what he says about it
SUBJECTS = {
    "animals": (
        """animal animals bear bears bee bees bird birds cat cats cow cows dinosaur
        dinosaurs dog dogs dolphin dolphins elephant elephants fossil goat goats
        gorilla horse horses kitten monkey monkeys octopus otter owl panda pandas
        parrot penguin penguins puppy seal seals sheep squirrel tortoise turtle turtles
        whale whales wolf wolves zoo""",
        [
            "Animal news. So, basically, my family.",
            "Psst. It's about one of us. An animal.",
            "I might know them. Don't quote me.",
        ],
    ),
    "space": (
        """asteroid astronaut astronauts astronomers comet eclipse galaxy jupiter lunar
        mars meteor meteorite moon nasa planet planets satellite saturn space
        spacecraft telescope""",
        [
            "It's about SPACE. Close the door.",
            "News from upstairs. All the way upstairs.",
            "I heard this from the Moon. Sort of.",
        ],
    ),
    "science": (
        """ancient archaeologist archaeologists archaeology dna discovery excavation
        experiment mummy physicist physicists pyramid research researchers roman
        science scientist scientists shipwreck species study tomb""",
        [
            "The scientists have been whispering again.",
            "Somebody in a lab coat knows something.",
            "They've looked into it. Properly. With forms.",
        ],
    ),
    "computers": (
        """ai app apple apps chatbot chip chips computer computers google instagram
        internet iphone meta microsoft nvidia online openai robot robots smartphone
        software startup tech technology tiktok whatsapp youtube""",
        [
            "The computers are at it again. Look busy.",
            "Tech gossip. I got it from a printer.",
            "Lean in. The internet might be listening.",
        ],
    ),
    "money": (
        """bank banks billion billionaire business businesses company dollar economy
        euro inflation investors market markets million oil price prices retailer
        shares shop shoppers shops tariff tariffs tax taxes trade""",
        [
            "It's rude to talk about money. Anyway.",
            "Money talk. Keep your voice down.",
            "I followed the money. My feet hurt.",
        ],
    ),
    "sport": (
        """athlete athletes champion championship chess coach cricket cup cyclist fifa
        football footballer formula goal goals marathon match medal olympic olympics
        rugby stadium team tennis tournament wimbledon""",
        [
            "Sport! I don't know the rules. I have views.",
            "I watched this through a window. Sort of.",
            "Everyone at the bus stop will be on about this.",
        ],
    ),
    "show business": (
        """actor actors actress album artist band bollywood celebrity cinema concert
        eurovision fashion film films hollywood museum music musician netflix novel
        oscar oscars painting paintings pop singer song songs star theatre""",
        [
            "Showbiz. Sit. I've been holding this in.",
            "Famous people. I've put my good scarf on.",
            "Darling. DARLING. You have to see this.",
        ],
    ),
    "food": (
        """bakery baker beer bread cafe cake cheese chef chocolate coffee cook cooking
        food meal pizza recipe restaurant tea wine""",
        [
            "It's about food. You have my full attention.",
            "Kitchen gossip. The very best kind.",
            "I read this one with a snack.",
        ],
    ),
    "royals": (
        """crown duchess duke emperor king palace prince princess queen royal royals
        throne""",
        [
            "Palace news. I've straightened my scarf.",
            "One hears things. One is telling you.",
            "Royal gossip. Little finger out, please.",
        ],
    ),
    "politics": (
        """ballot cabinet congress election elections government leader leaders minister
        ministers parliament party president poll polls prime senate summit treaty vote
        voters votes""",
        [
            "Politics. I listened at the door for you.",
            "Everyone's got an opinion on this. Get yours.",
            "You'll want this before the group chat does.",
        ],
    ),
}

ENDINGS = ["Go on >", "And then what? >", "Tell me everything >", "Wait, what? >"]
PLAIN_ENDING = "Read it >"


def words_in(story):
    text = f"{story['headline']} {story['summary']}".lower()
    return re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", text)


def has_any(story, starts, whole_words):
    parts = []
    for word in words_in(story):  # "air-strike" is also "airstrike", "air", "strike"
        parts += [word.replace("-", ""), *word.split("-")]
    return any(p in whole_words or p.startswith(tuple(starts)) for p in parts)


def is_sad(story):
    return has_any(story, SAD_STARTS, SAD_WORDS)


def is_touchy(story):
    return has_any(story, TOUCHY_STARTS, TOUCHY_WORDS)


def subject_of(story):
    """What it's about, going by the headline first, or None."""
    if is_sad(story) or is_touchy(story):
        return None
    for text in ({**story, "summary": ""}, story):
        words = words_in(text)
        for subject, (known, _) in SUBJECTS.items():
            if any(word in known.split() for word in words):
                return subject
    return None


def tell(stories, day):
    """An opener and an ending for each story. The same all day, with no repeats."""
    dice = random.Random(day)  # the same day always rolls the same numbers
    piles = {}

    def draw(name, lines):
        if not piles.get(name):
            piles[name] = dice.sample(lines, len(lines))
        return piles[name].pop()

    told = []
    for story in stories:
        subject = subject_of(story)
        if is_sad(story):
            told.append((draw("sad", SAD_LINES), PLAIN_ENDING))
        elif subject is None:
            told.append((draw("curious", CURIOUS_LINES), PLAIN_ENDING))
        else:
            # After three about one subject, he runs out of things to say about it
            used_up = piles.get(subject) == []
            lines = CURIOUS_LINES if used_up else SUBJECTS[subject][1]
            opener = draw("curious" if used_up else subject, lines)
            told.append((opener, draw("endings", ENDINGS)))
    return told


def juiciest(stories):
    """The subject of the first story that he can gossip about, or None."""
    return next((subject for subject in map(subject_of, stories) if subject), None)
