"""Opens the elephant by itself when you log in to your Mac."""

import plistlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "pixel-elephant"
NOTE = Path.home() / "Library" / "LaunchAgents" / f"{NAME}.plist"


def is_on():
    return NOTE.exists()


def turn_on():
    """Leave macOS a note. It reads these notes each time you log in."""
    NOTE.parent.mkdir(parents=True, exist_ok=True)
    instructions = {
        "Label": NAME,
        "ProgramArguments": [sys.executable, str(HERE / "elephant.py")],
        "WorkingDirectory": str(HERE),
        "RunAtLoad": True,
        "ProcessType": "Interactive",
        "LimitLoadToSessionType": "Aqua",
        "StandardOutPath": str(HERE / "elephant.log"),
        "StandardErrorPath": str(HERE / "elephant.log"),
    }
    NOTE.write_bytes(plistlib.dumps(instructions))


def turn_off():
    NOTE.unlink(missing_ok=True)


def switch(on):
    if on:
        turn_on()
    else:
        turn_off()
