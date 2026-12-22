# Pixel elephant

A small pixel elephant that lives on your Mac desktop, behind your windows.

## What it does so far

- Stands, breathes, blinks and flicks an ear
- Goes for short strolls around wherever you put it
- Sits down to look at you, and naps
- Dangles its legs when you pick it up

## Run it

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python elephant.py
```

Drag it to move it. Right click for a menu with Close.

## The files

- `elephant.py`: how it behaves
- `elephant_art.py`: the pictures, one letter per pixel
- `square.py`: the first experiment
- `mac_desktop.py`: keeps it on the desktop, behind other windows
