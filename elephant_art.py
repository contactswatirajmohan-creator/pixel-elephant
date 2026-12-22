# Every letter is one pixel. A dot means "see-through".
COLOURS = {
    "o": "#3e3c4e",  # outline
    "d": "#7d8196",  # dark grey
    "g": "#a3a8bb",  # soft grey
    "l": "#c4c8d7",  # light grey
    "w": "#eceef5",  # toenails
    "p": "#e8b0b8",  # pink ears and cheek
    "e": "#262432",  # eye
    "W": "#ffffff",  # sparkle in the eye
    "r": "#e27056",  # scarf
    "R": "#b84e3e",  # scarf shadow
    "c": "#f7eede",  # scarf fringe
}

# Standing still
STAND = [
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    ".............oo...oooooo........",
    "...........ooggooolllllloo......",
    "..........oggggggollllllllo.....",
    ".........oggggggggoggggggggo....",
    ".........ogggppggggoggdddggo....",
    "........ogggpppppggoggooogggo...",
    "........oggppppppggoggeWWgggo...",
    "........oggppppppggoggeeegggo...",
    "........oggpppppppgoggoeegggo...",
    ".......ooggppppppggoppggggggo...",
    ".....oologgppppppggoppggggggo...",
    "....olgggoggpppppggoggggggggo...",
    "....oggggogggppgggogggogggddooo.",
    "...oggggggoggggggogggggoggggoggo",
    "..oogggggggooggoooooooooggddoggo",
    ".ogogggggggggoorrrrrrrrrogggoggo",
    ".ogoggggggggggoooorRrrRooggggggo",
    "..ooggggggggggorrrooooo.oggggggo",
    "....ogggggggggorrroo.....oggggo.",
    "....ogggggggggorrroo......oooo..",
    "....oggggddddgocccoo............",
    "....oggggddddggooodo............",
    "....oggggooooggggodo............",
    "....owgwgodoowgwgodo............",
    ".....oooooo..oooooo.............",
    "................................",
    "................................",
]

# Head and scarf one pixel lower
BREATHE = [
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    ".............oo...oooooo........",
    "...........ooggooolllllloo......",
    "..........oggggggollllllllo.....",
    ".........oggggggggoggggggggo....",
    ".........ogggppggggoggdddggo....",
    "........ogggpppppggoggooogggo...",
    "........oggppppppggoggeWWgggo...",
    "........oggppppppggoggeeegggo...",
    ".......ooggpppppppgoggoeegggo...",
    ".....oologgppppppggoppggggggo...",
    "....olggoggppppppggoppggggggo...",
    "....oggggoggpppppggoggggggggo...",
    "...ogggggogggppgggogggogggddooo.",
    "..ooggggggoggggggogggggoggggoggo",
    ".ogogggggggooggoooooooooggddoggo",
    ".ogogggggggggoorrrrrrrrrogggoggo",
    "..ooggggggggggoooorRrrRooggggggo",
    "....ogggggggggorrrooooo.oggggggo",
    "....ogggggggggorrroo.....oggggo.",
    "....oggggddddgorrroo......oooo..",
    "....oggggddddgocccoo............",
    "....oggggooooggooodo............",
    "....owgwgodoowgwgodo............",
    ".....oooooo..oooooo.............",
    "................................",
    "................................",
]

# Like STAND, with new rows for the closed eye
BLINK = STAND.copy()
BLINK[9:14] = [
    ".........ogggppggggogggggggo....",
    "........ogggpppppggoggggggggo...",
    "........oggppppppggogegggeggo...",
    "........oggppppppggoggeeegggo...",
    "........oggpppppppgoggggggggo...",
]

# Like STAND, with new rows for the lifted ear
EAR = STAND.copy()
EAR[4:21] = [
    "...........ooo..................",
    "..........ogggoo..oooooo........",
    ".........oggggggoolllllloo......",
    "........oggggggggollllllllo.....",
    ".......ogggppppggogggggggggo....",
    ".......oggppppppggogggdddggo....",
    ".......oggppppppggogggooogggo...",
    ".......oggppppppggogggeWWgggo...",
    ".......oggppppppggogggeeegggo...",
    ".......oggppppppggogggoeegggo...",
    ".......oggppppppgoggppggggggo...",
    ".....oologgppppggoggppggggggo...",
    "....olgggoggggggogggggggggggo...",
    "....ogggggogggooggggggogggddooo.",
    "...ogggggggooogogggggggoggggoggo",
    "..oogggggggggggoooooooooggddoggo",
    ".ogoggggggggggorrrrrrrrrogggoggo",
]

FRAMES = {"stand": STAND, "breathe": BREATHE, "blink": BLINK, "ear": EAR}
