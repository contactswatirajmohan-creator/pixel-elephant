"""The colours of his world by day, when the sun rises and sets, and at night.

sun.py knows which of the three it is. Every picture of the outdoors asks for its
colours here, so that they all agree.
"""

import sun

# The land on the Progress and Goals pages. "sky" goes from the top down.
LAND = {
    sun.DAY: {
        "sky": [
            "#86bfdf", "#93c7e2", "#a1cfe5", "#b0d7e8",
            "#c0dfea", "#d2e7eb", "#e6eee6",
        ],
        "far hill": "#a3c2b4",
        "hill": "#83ab8b",
        "grass": "#86b574",
        "tuft": "#6f9f61",
        "road": "#e2d2ab",
        "road edge": "#bda77c",
        "moon": "#dcebee",
        "moon spots": "#bcd8e2",
        "fog": (255, 252, 244, 222),
        "line": "#cfe0e2",
    },
    sun.GLOW: {
        "sky": [
            "#6f628f", "#8a7099", "#a97f9d", "#c98f99",
            "#e2a292", "#f0b78f", "#f7cd9a",
        ],
        "far hill": "#8f6e8a",
        "hill": "#6f5c7d",
        "grass": "#6d7864",
        "tuft": "#838d6f",
        "road": "#cfab90",
        "road edge": "#977a77",
        "moon": "#f6e6cf",
        "moon spots": "#dfc3ad",
        "fog": (250, 226, 212, 212),
        "line": "#a98099",
    },
    sun.NIGHT: {
        "sky": [
            "#262345", "#322c55", "#453a68", "#5e4a7a",
            "#7c5d88", "#9d7391", "#c08f97",
        ],
        "far hill": "#4b4270",
        "hill": "#3a3560",
        "grass": "#35406a",
        "tuft": "#435183",
        "road": "#8a7a94",
        "road edge": "#6a5c7c",
        "moon": "#f3ead2",
        "moon spots": "#d8cba9",
        "fog": (196, 190, 220, 205),
        "line": "#4b4270",
    },
}

# His world, on the World page. It's greener there.
WORLD = {
    sun.DAY: {
        "sky": [
            "#7fc3cf", "#8ecbd2", "#9ed3d5", "#b0dbd8",
            "#c3e3da", "#d6eadb", "#e9f1dc",
        ],
        "far hill": "#9cc7a8",
        "meadow": "#7fb27c",
        "tuft": "#659a66",
        "path": "#dccf9f",
        "path edge": "#b0a274",
        "still dark": "#5f8a80",
    },
    sun.GLOW: {
        "sky": [
            "#5d6a8f", "#7a7599", "#9c839c", "#c09398",
            "#dda78f", "#efbd8d", "#f8d49b",
        ],
        "far hill": "#76808a",
        "meadow": "#5c7566",
        "tuft": "#748b70",
        "path": "#c4a988",
        "path edge": "#8e7a66",
        "still dark": "#40515c",
    },
    sun.NIGHT: {
        "sky": [
            "#12243a", "#17324a", "#1f465a", "#2c5f68",
            "#458076", "#7aa585", "#b9c795",
        ],
        "far hill": "#2f5a62",
        "meadow": "#27464c",
        "tuft": "#35605f",
        "path": "#8c8a6e",
        "path edge": "#5d6656",
        "still dark": "#1b3242",
    },
}


def on_land():
    return LAND[sun.sky_now()]


def on_world():
    return WORLD[sun.sky_now()]


def is_night():
    return sun.sky_now() == sun.NIGHT
