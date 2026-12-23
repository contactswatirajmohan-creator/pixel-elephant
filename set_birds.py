"""October's pictures: dinosaurs turning into birds.

The shape of these files is explained in month_sets.py. Every fact was checked on
23 December 2026, against:
nhm.ac.uk (dino directory, how dinosaurs evolved into birds), audubon.org,
jesus.cam.ac.uk, smithsonianmag.com
"""

from month_art import cut_out

ABOUT = "dinosaurs turning into birds, from a fluffy dinosaur to a pigeon"

PICTURES = cut_out(
    """
..........kkk.
.........kook.
kkk.....kowkok
kwokk..kkooook
.kkwokkooookk.
...kkooooowk..
....koooowk...
....kookkk....
....kok.kok...
....kok.kok...
...kkok.kkok..
...kkkk.kkkk..

.........kkkk.
........ktywkk
......kttttttk
kk....ktttkkkk
ktkk..kttk....
kttnkkkttk....
.knttttttnk...
..kkttttnnkk..
....ktttknnnk.
....kttnkkkk..
....ktkktk....
....kwk.kwk...
....kwk.kwk...
...kwwkkwwk...
...kkkk.kkkk..

............kk
...kk......kyk
..kAAkk...kAAk
.kAAaaAk.kAwkk
.kAaaaaAkAAAAk
..kAaaaaAAAAkk
...kAaaaAAAk..
kkkkAAaaAAk...
kAaaAAAAAAk...
kAAAaakkAk....
kkkkkk.kyk....
......kyyyk...
......kkkkk...

..kkkk........
.kwwwwk.......
kkkwkwk.......
kyyywwwk......
kwkwkwwwkkkkk.
kyyykwwwaaaaak
.kkkwwwaaaaaak
...kwwwwaaaak.
...kwwwwwakkkk
....kwwwwwkkkk
.....kkkkkk...
......kok.....
.....koook....
.....kkkkk....

...kkkk.......
..kAAAAk......
.kAAoAAk......
kwwkkAAk......
.kkgVgVk......
..kVgVgAkkkk..
..kgVgaaaaaakk
..kaaaaakaaaak
..kaaaaaaakkkk
...kaaakaaaAAk
...kaaaaaakkk.
....kkkkkk....
.....kr.kr....
....krrkrrk...
....kkkkkkk...
"""
)

KINDS = [
    {
        "picture": PICTURES[0],
        "name": "Sinosauropteryx",
        "like": "a small dinosaur",
        "says": "It's got fluff. It hasn't thought about flying. Yet.",
        "is": "A little hunter on two legs, with thin feathers like hair. They were "
        "for keeping warm, probably.",
        "facts": [
            "It was the first dinosaur to be found with feathers, in China in 1996.",
            "We know what colour it was: red-brown, with a stripy tail.",
            "One of them still had its last meal inside it. It was a lizard.",
        ],
    },
    {
        "picture": PICTURES[1],
        "name": "Velociraptor",
        "like": "",
        "says": "It's the size of a turkey, and it knows that you know.",
        "is": "A quick hunter with long feathers on its arms. It couldn't fly.",
        "facts": [
            "It was about as big as a turkey. The films made it much bigger.",
            "Bumps on its arm bone show where the long feathers were.",
            "It walked on two toes, and it held its big claw up off the ground.",
        ],
    },
    {
        "picture": PICTURES[2],
        "name": "Archaeopteryx",
        "like": "\"ancient wing\"",
        "says": "It jumped off something, and it didn't land straight away!",
        "is": "Half dinosaur, half bird. It had proper wings, but also teeth and a "
        "long, bony tail.",
        "facts": [
            "It lived about 150 million years ago, in what's now Germany.",
            "The first fossil of it to be found was only one feather.",
            "At least one of its wing feathers was black. We can still tell.",
        ],
    },
    {
        "picture": PICTURES[3],
        "name": "Ichthyornis",
        "like": "a seabird with teeth",
        "says": "It's nearly a seagull. It's got the attitude already.",
        "is": "It flew like a modern bird, and it looked like one, until it opened "
        "its mouth.",
        "facts": [
            "It was about as big as a small gull, and it had teeth.",
            "It may have caught fish while it was flying over the sea.",
            "It lived about 85 million years ago, in what's now the middle of North "
            "America.",
        ],
    },
    {
        "picture": PICTURES[4],
        "name": "Pigeon",
        "like": "a dinosaur, really",
        "says": "A real, live dinosaur. It's after my sandwich.",
        "is": "Birds didn't only come from dinosaurs. They are dinosaurs, and they're "
        "the ones that are left.",
        "facts": [
            "A pigeon comes from the same group of dinosaurs as Tyrannosaurus rex.",
            "Birds with beaks were the only dinosaurs that lived after the asteroid, "
            "66 million years ago.",
            "Their beaks may have saved them. They could eat seeds when everything "
            "else had gone.",
        ],
    },
]

HONEST = (
    "I've put these in order of how much like a bird they are, not in order of "
    "time.\n\n"
    "Archaeopteryx is the oldest one here, at about 150 million years. Velociraptor "
    "lived about 75 million years later. So it isn't anybody's grandmother. It's a "
    "cousin that never took up flying.\n\n"
    "That's normal. When something new comes along, the old kind doesn't have to "
    "leave."
)
