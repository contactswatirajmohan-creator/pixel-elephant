"""Small sums with months. A month is written like "2027-01"."""

from datetime import date

import habits

HOW_MANY = 12


def goal_year():
    """The year that goals are for. In December, that's the next one."""
    year, month = habits.today().split("-")[:2]
    return int(year) + (month == "12")


def this_month():
    return habits.today()[:7]


def after(month, by=1):
    year, number = int(month[:4]), int(month[5:7])
    count = year * 12 + number - 1 + by  # months since the year 0
    return f"{count // 12:04}-{count % 12 + 1:02}"


def before(month):
    return after(month, -1)


def next_twelve():
    """This month, and the eleven after it."""
    return [after(this_month(), by) for by in range(HOW_MANY)]


def name(month):
    return date.fromisoformat(f"{month}-01").strftime("%B")


def short_name(month):
    return date.fromisoformat(f"{month}-01").strftime("%b")


def is_month(text):
    try:
        return bool(date.fromisoformat(f"{text}-01"))
    except (TypeError, ValueError):
        return False
