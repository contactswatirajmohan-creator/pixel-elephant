"""Pictures of things: his bag, the sign he leaves behind, and his souvenirs.

One letter is one pixel, like elephant_art.py. A dot means "see-through".
"""

COLOURS = {
    "o": "#3e3c4e",  # outline
    "y": "#f6c844",  # bumblebee yellow
    "b": "#262432",  # bumblebee black
    "c": "#fdf8ec",  # cream
    "t": "#c99b6b",  # light wood
    "n": "#8a6444",  # dark wood
    "r": "#a8424a",  # red
    "p": "#e8b0b8",  # pink
    "v": "#7a5aa8",  # violet
    "l": "#b9a2dc",  # light violet
    "g": "#a3a8bb",  # grey
    "s": "#4fa3ae",  # sea blue
    "d": "#2f6f86",  # deep blue
    "a": "#a9e0e0",  # pale blue
    "w": "#ffffff",  # white
    "m": "#5f9e6e",  # leaf green
    "e": "#3f7a56",  # dark green
}

# A stick over his shoulder, with everything he owns in it
BAG = [
    ".rrrr......",
    "rrcrrr.....",
    "rrrrcrn....",
    "rcrrrr.nn..",
    ".rrrr....nn",
]
BAG_SPOT = (0, 9)  # where it goes on his 32 by 32 picture

SIGN = [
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
    "....oooooooooooooooooooooo......",
    "....ottttttttttttttttttttoo.....",
    "....ottttbbbtbtbtbbbttttttoo....",
    "....ottttbtbtbtbttbttttttttoo...",
    "....ottttbtbtbtbttbtttttttttoo..",
    "....ottttbtbtbtbttbttttttttoo...",
    "....ottttbbbtbbbttbtttttttoo....",
    "....ottttttttttttttttttttoo.....",
    "....onnnnnnnnnnnnnnnnnnnnoo.....",
    "....oooooooooooooooooooooo......",
    "............onnto...............",
    "............onnto...............",
    "...........yyyyyyy..............",
    "...........bbbbbbb..............",
    "............onyyy...............",
    "............onbbb...............",
    "............onyyy...............",
    "............onnto...............",
    ".........o..onnto..o............",
    ".........oooooooooo.............",
    "................................",
    "................................",
]

JAR = [
    "................",
    "....nnnnnnnn....",
    "....ntttttttn...",
    ".....oooooo.....",
    "....oaaaaaao....",
    "...oaaaaaaaao...",
    "..oaaaayyaaaao..",
    "..oaaayyyyaaao..",
    "..oaayyccyyaao..",
    "..oaayccbcyaao..",
    "..oaayccbbyaao..",
    "..oaayyccyyaao..",
    "..oaaayyyyaaao..",
    "..oaaaaaaaaaao..",
    "...oooooooooo...",
    "................",
]
BULB = [
    "................",
    ".....oooooo.....",
    "....occccyyo....",
    "...occccyyyyo...",
    "...occyyyyyyo...",
    "...ocyyoyoyyo...",
    "...oyyyoyoyyo...",
    "...oyyyoooyyo...",
    "....oyyyoyyo....",
    ".....oyyoyo.....",
    ".....oooooo.....",
    ".....oggggo.....",
    ".....oooooo.....",
    ".....oggggo.....",
    "......oooo......",
    "................",
]
BELL = [
    "................",
    ".......oo.......",
    "......o..o......",
    ".......oo.......",
    "......oyyo......",
    ".....oycyyo.....",
    "....oycyyyyo....",
    "....oycyyyyo....",
    "....osyyyyyo....",
    "...osssyyyyyo...",
    "...oyssyyyyso...",
    "..oyyyyyyyssso..",
    "..oooooooooooo..",
    "......obbo......",
    "...a...oo...a...",
    ".a...a....a...a.",
]
BOOK = [
    "................",
    "................",
    "..oooooooooooo..",
    ".orrrrrrrrrrrro.",
    ".orrryyyyyyrrro.",
    ".orrrrrrrrrrrro.",
    ".orryyyyyyyyrro.",
    ".orrrrrrrrrrrro.",
    ".orrrrrrrrrrrooo",
    ".orrrrrrrrroocco",
    ".orrrrrrroocccco",
    ".orrrrroocccccco",
    ".ooooooccccccoo.",
    ".occcccccccoo...",
    ".oooooooooo.....",
    "................",
]
CUP = [
    "................",
    "......g...g.....",
    ".....g...g......",
    "......g...g.....",
    "................",
    "..ooooooooooo...",
    "..onnnnnnnnnooo.",
    "..occcccccccocco",
    "..ocppcppccco.oo",
    "..occpppcccco.oo",
    "..occcpcccccoco.",
    "...occcccccooo..",
    "....occcccco....",
    ".oooooooooooooo.",
    "..oaaaaaaaaaao..",
    "...oooooooooo...",
]
GLOBE = [
    ".....oooooo.....",
    "...ooaaaaaaoo...",
    "..oaawaaaaawao..",
    "..oaaaawwaaaao..",
    ".oawaaaoobaaaao.",
    ".oaaaaaoyoaawao.",
    ".oaaawaooaaaaao.",
    ".oaaaaaoyoaaaao.",
    ".oawaaaoooawaao.",
    ".oaaaaooooaaaao.",
    "..owwwwwwwwwwo..",
    "..oowwwwwwwwoo..",
    "...oooooooooo...",
    "..onnnnnnnnnno..",
    ".onttttttttttno.",
    ".oooooooooooooo.",
]
STAMP = [
    "................",
    "......oooo......",
    ".....osssso.....",
    ".....osasso.....",
    ".....ossddo.....",
    "......osdo......",
    "......osdo......",
    ".....ossddo.....",
    "...oosssdddoo...",
    "..osssssddddddo.",
    "..oooooooooooo..",
    "..ovvvvvvvvvvo..",
    "...oooooooooo...",
    "................",
    ".vvv.v.vv.vvv.v.",
    "................",
]
MATCHES = [
    "................",
    "........v.......",
    ".......vlv......",
    "......vlwlv.....",
    ".......vlv......",
    "........v.......",
    "........t.......",
    "........t.......",
    "..oooooootooooo.",
    "..occcccctcccco.",
    "..ooooooooooooo.",
    "..ovvyvvvvvyvvo.",
    "..ovyyyvvvyyyvo.",
    "..ovvyvvvvvyvvo.",
    "..ooooooooooooo.",
    "................",
]

# A door on your map. "k" is painted in a different colour for each kind
DOOR_SHUT = [
    "...........",
    ".ooooooooo.",
    ".okkkkkkko.",
    ".okkkkkkko.",
    ".okkkkkkko.",
    ".okkkkkcko.",
    ".okkkkkkko.",
    ".okkkkkkko.",
    ".okkkkkkko.",
    ".okkkkkkko.",
    ".ooooooooo.",
]
DOOR_OPEN = [
    ".........oo",
    ".ooooooooko",
    ".occcccokko",
    ".occcccokko",
    ".occcccokko",
    ".occcccocko",
    ".occcccokko",
    ".occcccokko",
    ".occcccokko",
    ".ooooooooko",
    ".........oo",
]
STAR = [
    "...........",
    ".....o.....",
    "....oyo....",
    "....oyo....",
    ".oooyyyooo.",
    ".oyyyyyyyo.",
    "..oyyyyyo..",
    "...oyyyo...",
    "..oyyoyyo..",
    "..ooo.ooo..",
    "...........",
]
