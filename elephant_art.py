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

# Sitting down, facing you
SIT = [
    "................................",
    "................................",
    "................................",
    "................................",
    ".............oooooo.............",
    ".....oooo..oolllllloo..oooo.....",
    "...ooggggoollllllllllooggggoo...",
    "..oggggggoggggggggggggoggggggo..",
    "..oggggpgoggggggggggggogpggggo..",
    ".oggggppogdddggggggdddgoppggggo.",
    ".ogggpppogoooggggggooogopppgggo.",
    ".ogggpppogeWWggggggeWWgopppgggo.",
    ".oggppppogeeeggggggeeegoppppggo.",
    ".ogggpppogeeeggggggeeegopppgggo.",
    ".ogggpppoggggggggggggggopppgggo.",
    "..ogggpppppggoggggoggpppppgggo..",
    "..oggggpgppggogddgoggppgpggggo..",
    "...ooggggooggoggggoggooggggoo...",
    ".....oooo.oooogddgoooo.oooo.....",
    ".........oyyboggggoyybo.........",
    ".........oyyogggggooooo.........",
    "........ogoooggggooyyyoo........",
    "........oggggoooolobbboo........",
    "........oggglllllloyyyoo........",
    "........oooglllllloyyyoo........",
    ".......ogggollllllloooggo.......",
    ".......oggggolllllloggggo.......",
    ".......oggggolllllloggggo.......",
    ".......owgwgogllllgogwgwo.......",
    "........ooooooggggoooooo........",
    "..............oooo..............",
    "................................",
]

# Sitting, head one pixel lower
SIT_BREATHE = [
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    ".............oooooo.............",
    ".....oooo..oolllllloo..oooo.....",
    "...ooggggoollllllllllooggggoo...",
    "..oggggggoggggggggggggoggggggo..",
    "..oggggpgoggggggggggggogpggggo..",
    ".oggggppogdddggggggdddgoppggggo.",
    ".ogggpppogoooggggggooogopppgggo.",
    ".ogggpppogeWWggggggeWWgopppgggo.",
    ".oggppppogeeeggggggeeegoppppggo.",
    ".ogggpppogeeeggggggeeegopppgggo.",
    ".ogggpppoggggggggggggggopppgggo.",
    "..ogggpppppggoggggoggpppppgggo..",
    "..oggggpgppggogddgoggppgpggggo..",
    "...ooggggooggoggggoggooggggoo...",
    ".....ooooooooogddgooooooooo.....",
    ".........oyyboggggoyybo.........",
    "........ooyyogggggoooooo........",
    "........ogoooggggooyyyoo........",
    "........ogggloooolobbboo........",
    "........oooglllllloyyyoo........",
    ".......ogggolllllloyyyogo.......",
    ".......oggggolllllloooggo.......",
    ".......oggggolllllloggggo.......",
    ".......owgwgogllllgogwgwo.......",
    "........ooooooggggoooooo........",
    "..............oooo..............",
    "................................",
]

# Like SIT, with both eyes closed
SIT_BLINK = SIT.copy()
SIT_BLINK[9:14] = [
    ".oggggppoggggggggggggggoppggggo.",
    ".ogggpppoggggggggggggggopppgggo.",
    ".ogggpppoegggeggggegggeopppgggo.",
    ".oggppppogeeeggggggeeegoppppggo.",
    ".ogggpppoggggggggggggggopppgggo.",
]

# Napping, breathing out
NAP_1 = [
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "................................",
    "...........................wwww.",
    ".............................w..",
    "....................oo......w...",
    "..............oooooollooo..wwww.",
    "............oogggolllllllo......",
    ".........oooggggggogggggggo.....",
    "......ooologgggggggogggggggo....",
    "....oollllogggpppgggoggggggo....",
    "...oggggggoggpppppggoggggggo....",
    "...oggggggoggpppppggoeggegggo...",
    "..ogggggggoggpppppggogeeggggo...",
    "..ogggggggoggpppppggppgggggoo...",
    "..ogggggggogggpppggoppgggggggo..",
    ".ooggggggggoggggggoggggggggggoo.",
    "ogooooooogggoogggooooggggggdgdgo",
    "ogoogggggogggooooyybyogggggggggo",
    ".o.oggwgwogggoyybyybyooooggggggo",
    "....oooooooooooooooooo...oooooo.",
    "................................",
    "................................",
]

# Napping, breathing in, with a bigger z
NAP_2 = NAP_1.copy()
NAP_2[4:28] = [
    ".........................wwwwww.",
    ".............................w..",
    "............................w...",
    "...........................w....",
    "..........................w.....",
    ".........................wwwwww.",
    "................................",
    "................................",
    "...........................wwww.",
    ".............................w..",
    "....................oo......w...",
    ".................ooollooo..wwww.",
    ".............ooooolllllllo......",
    "............ogggggogggggggo.....",
    ".......ooooogggggggogggggggo....",
    ".....oolllogggpppggogggggggo....",
    "....ollllloggpppppggoggggggo....",
    "...oggggggoggpppppggoeggegggo...",
    "..ogggggggoggpppppggogeeggggo...",
    "..ogggggggoggpppppggppgggggoo...",
    "..ogggggggoggpppppgoppgggggggo..",
    ".ooggggggggoggpppggogggggggggoo.",
    "ogooooooogggogggggoooggggggdgdgo",
    "ogoogggggogggoooooybyogggggggggo",
]

# The same two in bed. There, his Zs are drawn over the bed instead
IN_BED_1, IN_BED_2 = (
    [row.replace("w", ".") if number < 16 else row for number, row in enumerate(rows)]
    for rows in (NAP_1, NAP_2)
)
QUILT = ["#c8505a", "#f6c844", "#9fd3c7", "#b9a2dc", "#e8b0b8"]

# Being carried, with dangling legs
CARRIED_1 = [
    "................................",
    "...........ooo..................",
    "..........ogggoo..oooooo........",
    ".........oggggggoolllllloo......",
    "........oggggggggollllllllo.....",
    ".......ogggppppggoggggoogggo....",
    ".......oggppppppggoggoWWoggo....",
    ".......oggppppppggoggWeeWgggo...",
    ".......oggppppppggogoWeeWoggo...",
    ".......oggppppppggoggWeeWgggo...",
    ".......oggppppppggoggoWWogggo...",
    ".......oggppppppgoggpgooggggo...",
    ".....oologgppppggoggppggggggo...",
    "....olgggoggggggogggggggggggo...",
    "....ogggggogggooggggggggggddooo.",
    "...ogggggggooogoggggggooggggoggo",
    "..oogggggggggggoooooooooggddoggo",
    ".ogoggggggggggoyybyybyybogggoggo",
    "...oggggggggggooooyybyyooggggggo",
    "...oggggggggggoyyyooooo.oggggggo",
    "....ogggggggggobbbooo....oggggo.",
    "....oggggggggggggggdo...........",
    "....oggggggggggggoddo...........",
    "....oggggggggggggoddo...........",
    "....oggggoddoggggoddo...........",
    "....oggggoddoggggoddo...........",
    "....oggggoddoggggoddo...........",
    "....owgwgoddowgwgoddo...........",
    ".....ooooooo.ooooooo............",
    "................................",
    "................................",
    "................................",
]

# Being carried, legs swinging the other way
CARRIED_2 = CARRIED_1.copy()
CARRIED_2[20:29] = [
    "...oggggggggggobbboodo...oggggo.",
    "...ogggggggggggggggddo..........",
    "...ogggggggggggggodddo..........",
    "...oggggogggggggoodddo..........",
    "...oggggoodoggggoodddo..........",
    "...oggggoodoggggoodddo..........",
    "...oggggoodoggggoodddo..........",
    "...owgwgoodowgwgoodddo..........",
    "....oooo..oooooo..ooo...........",
]

# Doing paperwork, eyes on the page
WORK_1 = SIT.copy()
WORK_1[10:30] = [
    ".ogggpppoggggggggggggggopppgggo.",
    ".ogggpppogoooggggggooogopppgggo.",
    ".oggppppogeeeggggggeeegoppppggo.",
    ".ogggpppogWWeggggggWWegopppgggo.",
    ".ogggpppoggggggggggggggopppgggo.",
    "..ogggpppppggoggggoggpppppgggo..",
    "..oggggpgppggogddgoggppgpggggo..",
    "...ooggggooggoggggoggooggggoo...",
    ".....oooo.oooogddgoooo.oooo.....",
    ".........oyyboggggoyybo.........",
    "........oooooooooooooooo........",
    "........oWWWWWWWWWWWWWWo........",
    "........oWdddddddddddWWo........",
    "......ooooWWWWWWWWWWWWoooo......",
    "......oggoddddddddddddoggo......",
    "......owwoWWWWWWWWWWWWowwo......",
    "......oooodddddWWWWWWWoooo......",
    ".......ooWWWWWWWWWWWWWWoo.......",
    ".......ooWWWWWWWWWWWWWWoo.......",
    "........oooooooooooooooo........",
]

# Doing paperwork, one line later
WORK_2 = WORK_1.copy()
WORK_2[13:27] = [
    ".ogggpppogeWWggggggeWWgopppgggo.",
    ".ogggpppoggggggggggggggopppgggo.",
    "..ogggpppppggoggggoggpppppgggo..",
    "..oggggpgppggogddgoggppgpggggo..",
    "...ooggggooggoggggoggooggggoo...",
    ".....oooo.oooogddgoooo.oooo.....",
    ".........oyyboggggoyybo.........",
    "........oooooooooooooooo........",
    "........oWWWWWWWWWWWWWWo........",
    "........oWdddddddddddWWo........",
    "......ooooWWWWWWWWWWWWoooo......",
    "......oggoddddddddddddoggo......",
    "......owwoWWWWWWWWWWWWowwo......",
    "......ooooddddddddddWWoooo......",
]

FRAMES = {
    "stand": STAND,
    "breathe": BREATHE,
    "blink": BLINK,
    "ear": EAR,
    "step 1": STEP_1,
    "step 2": STEP_2,
    "sit": SIT,
    "sit breathe": SIT_BREATHE,
    "sit blink": SIT_BLINK,
    "nap 1": NAP_1,
    "nap 2": NAP_2,
    "nap in bed 1": IN_BED_1,
    "nap in bed 2": IN_BED_2,
    "carried 1": CARRIED_1,
    "carried 2": CARRIED_2,
    "work 1": WORK_1,
    "work 2": WORK_2,
}

# The middle of his forehead in each picture, counted from the left and the top.
# A hat's bottom row goes one pixel under it.
HAT_SPOTS = {
    "stand": (21, 5),
    "breathe": (21, 6),
    "blink": (21, 5),
    "ear": (21, 5),
    "step 1": (21, 6),
    "step 2": (21, 6),
    "sit": (16, 4),
    "sit breathe": (16, 5),
    "sit blink": (16, 4),
    "nap 1": (21, 14),
    "nap 2": (21, 14),
    "nap in bed 1": (21, 14),
    "nap in bed 2": (21, 14),
    "carried 1": (21, 4),  # pulled down, because he's holding on to it
    "carried 2": (21, 4),
    "work 1": (16, 4),
    "work 2": (16, 4),
}

# Where the jewels go: the left end and the top of each picture, counted on STAND
JEWEL_SPOTS = {
    "trunk": (26, 22),
    "ear": (9, 17),
    "eyes": (18, 10),
    "ankle": (4, 26),
    "tail": (0, 17),
}
# His head goes up and down, so they move with it. This is how far down
HEAD_MOVES = {
    "stand": 0,
    "breathe": 1,
    "blink": 0,
    "ear": 0,
    "step 1": 1,
    "step 2": 1,
    "carried 1": -4,
    "carried 2": -4,
}
# When he sits he looks right at you, and when he naps he lies on half of it
SITTING_SPOTS = {"trunk": (13, 21), "ear": (2, 16), "eyes": (9, 10), "ankle": (7, 26)}
WORKING_SPOTS = {"ear": (2, 16), "eyes": (9, 10)}
NAPPING_SPOTS = {"ear": (12, 25), "eyes": (18, 20)}


def jewel_spots(frame):
    """Where each jewel goes in this picture of him. Some don't show in all of them."""
    if frame.startswith("sit"):
        spots, down = SITTING_SPOTS, frame == "sit breathe"
        moves = {part: down for part in ("trunk", "ear", "eyes")}
    elif frame.startswith("work"):
        spots, moves = WORKING_SPOTS, {}
    elif frame.startswith("nap"):
        spots, moves = NAPPING_SPOTS, {}
    else:
        down = HEAD_MOVES[frame]
        spots, moves = JEWEL_SPOTS, dict.fromkeys(("trunk", "ear", "eyes"), down)
        if frame.startswith("carried"):
            moves.update(ankle=-1, tail=down)
    return {part: (x, y + moves.get(part, 0)) for part, (x, y) in spots.items()}
