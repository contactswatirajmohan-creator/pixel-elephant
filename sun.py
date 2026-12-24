"""Where the sun is right now, so that the light in his world follows yours.

There's no website and no location to switch on. Your Mac already knows its time zone,
such as Europe/London, and has a list that says where on Earth each of them is. The
rest is sums: the day of the year says how far the Earth is tilted towards the sun, and
the hour says how far it has turned.
"""

import math
import re
from datetime import timezone
from functools import cache
from pathlib import Path

import diary

CLOCK = Path("/etc/localtime")  # a shortcut to the file of your time zone
PLACES = Path("/usr/share/zoneinfo/zone.tab")
LONDON, ELSEWHERE = 51.5, 25  # how far north, if the list doesn't know

# The colour at the top of the sky, and lower down
DAY = ("#8cc4e0", "#cfe8ee")
GLOW = ("#b0809c", "#f0b98d")  # sunrise and sunset
NIGHT = ("#262345", "#453a68")
HIGH_ENOUGH = 4  # how many degrees up the sun is when the pink has gone
LOW_ENOUGH = -6  # and how far below the edge of the world when it's dark


def degrees(written):
    """From "+513030", which is 51 degrees, 30 minutes and 30 seconds, to 51.5."""
    sign = -1 if written[0] == "-" else 1
    numbers = written[1:]
    whole = 2 if len(numbers) in (4, 6) else 3
    parts = numbers[:whole], numbers[whole : whole + 2], numbers[whole + 2 :] or "0"
    return sign * sum(int(part) / 60**place for place, part in enumerate(parts))


@cache
def find(zone):
    """Where the biggest city of this time zone is, or None."""
    try:
        for line in PLACES.read_text(encoding="utf-8").splitlines():
            columns = line.split("\t")
            if len(columns) > 2 and columns[2] == zone:
                north, east = re.findall(r"[+-]\d+", columns[1])
                return degrees(north), degrees(east)
    except (OSError, ValueError):
        pass
    return None


def where():
    """Some places have an older name that isn't in the list, such as Asia/Calcutta.

    Then the clock says how far east it is: the Earth turns 15 degrees every hour.
    """
    try:
        found = find(str(CLOCK.resolve()).split("zoneinfo/")[-1])
    except OSError:
        found = None
    if found:
        return found
    hours = diary.now().utcoffset().total_seconds() / 3600
    return ELSEWHERE if hours else LONDON, hours * 15


def height(moment, north, east):
    """How many degrees the sun is above the edge of the world. Under 0 it has set."""
    moment = moment.astimezone(timezone.utc)
    hour = moment.hour + moment.minute / 60
    turn = math.tau * (moment.timetuple().tm_yday - 1 + (hour - 12) / 24) / 365
    # The Earth leans, so the sun is higher in summer. This is by how much.
    lean = 0.006918 - 0.399912 * math.cos(turn) + 0.070257 * math.sin(turn)
    lean += 0.000907 * math.sin(2 * turn) - 0.006758 * math.cos(2 * turn)
    # And the sun runs up to a quarter of an hour early or late.
    early = 0.000075 + 0.001868 * math.cos(turn) - 0.032077 * math.sin(turn)
    early -= 0.014615 * math.cos(2 * turn) + 0.040849 * math.sin(2 * turn)
    noon = 12 - east / 15 - early * 229.18 / 60
    around = math.radians((hour - noon) * 15)
    north = math.radians(north)
    up = math.sin(north) * math.sin(lean)
    up += math.cos(north) * math.cos(lean) * math.cos(around)
    return math.degrees(math.asin(max(-1, min(1, up))))


def sky_now():
    """The two colours of the sky at this moment: DAY, GLOW or NIGHT."""
    now = height(diary.now(), *where())
    if now > HIGH_ENOUGH:
        return DAY
    return GLOW if now > LOW_ENOUGH else NIGHT


def bands(sky, count):
    """The colours from the top of the sky down to the bottom, in this many steps."""
    top, low = ([int(c[i : i + 2], 16) for i in (1, 3, 5)] for c in sky)
    found = []
    for band in range(count):
        part = band / max(1, count - 1)
        mixed = (round(a + (b - a) * part) for a, b in zip(top, low))
        found.append("#" + "".join(f"{one:02x}" for one in mixed))
    return found
