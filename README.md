# Pixel elephant

A small pixel elephant that lives on your Mac desktop, behind your windows.

## What it does so far

- Stands, breathes, blinks and flicks an ear
- Goes for short strolls around wherever you put it
- Sits down to look at you, and naps
- Dangles its legs when you pick it up
- Talks in silent speech bubbles, and shares a fact or a book every two hours

## Run it

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python elephant.py
```

Drag it to move it. Right click for a menu. Click a fact to look it up on Wikipedia.

## The files

- `elephant.py`: how it behaves
- `elephant_art.py`: the pictures, one letter per pixel
- `lines.py`: everything it says, easy to edit
- `bubble.py`: the speech bubble
- `deck.py`: shuffles the lines so they don't repeat too soon
- `square.py`: the first experiment
- `mac_desktop.py`: keeps it on the desktop, behind other windows
