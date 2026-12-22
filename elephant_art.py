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
    "y": "#f6c844",  # scarf, bumblebee yellow
    "b": "#262432",  # scarf, bumblebee black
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
    ".ogogggggggggooyybyybyybogggoggo",
    ".ogoggggggggggooooyybyyooggggggo",
    "..ooggggggggggoyyyooooo.oggggggo",
    "....ogggggggggobbboo.....oggggo.",
    "....ogggggggggoyyyoo......oooo..",
    "....oggggddddgoyyyoo............",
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
    ".ogogggggggggooyybyybyybogggoggo",
    "..ooggggggggggooooyybyyooggggggo",
    "....ogggggggggoyyyooooo.oggggggo",
    "....ogggggggggobbboo.....oggggo.",
    "....oggggddddgoyyyoo......oooo..",
    "....oggggddddgoyyyoo............",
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
    ".ogoggggggggggoyybyybyybogggoggo",
]

# Walking: like BREATHE, with the front leg reaching forward
STEP_1 = BREATHE.copy()
STEP_1[23:30] = [
    "...oggggggggggoyyyooooo.oggggggo",
    "...oggggggggggobbboo.....oggggo.",
    "...ogggggddddgoyyyoo......oooo..",
    "...oggggoddddgoyyyoo............",
    "...oggggoooooooooogo............",
    "...owgwgoodddoowgwgo............",
    "....oooo..ooo.ooooo.............",
]

# Walking: like BREATHE, with the back leg catching up
STEP_2 = BREATHE.copy()
STEP_2[24:30] = [
    "....ogggggggggobbboodo...oggggo.",
    "....oooggddddgoyyyoddo....oooo..",
    "....odoggddddgoyyyoddo..........",
    "....odoggggogggooodddo..........",
    "....odowgwgowgwgoodddo..........",
    ".....oooooo.oooo..ooo...........",
]

FRAMES = {
    "stand": STAND,
    "breathe": BREATHE,
    "blink": BLINK,
    "ear": EAR,
    "step 1": STEP_1,
    "step 2": STEP_2,
}
