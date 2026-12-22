# Pixel elephant

A small pixel elephant that lives on your Mac desktop, behind your windows.

## What it does so far

- A coloured square you can drag. Double click changes its colour.

## Run it

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python square.py
```

Drag it to move it. Right click to close it.

## The files

- `square.py`: the square
- `mac_desktop.py`: keeps it on the desktop, behind other windows
