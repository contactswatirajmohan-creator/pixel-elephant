"""Fetches ten world headlines a day from BBC News, and keeps every day's page."""

import xml.etree.ElementTree as ET
from datetime import date
from html import unescape

from PySide6.QtCore import QObject, QUrl, Signal
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkReply, QNetworkRequest

import diary
import habits
import safe_file

# A feed is a page made for programs: headlines and summaries, with no pictures or ads
FEED = "https://feeds.bbci.co.uk/news/world/rss.xml"
SOURCE = "BBC News"
HOME = "https://www.bbc.co.uk/news/world"
SITES = ("bbc.co.uk", "bbc.com")  # the only places a headline may take you
NOT_FOR_READING = ("/videos/", "/av/", "/sounds/", "/iplayer/")

FILE = diary.FOLDER / "news.json"
OLD = diary.FOLDER / "old-news"  # a small file for each day that has gone by
HOW_MANY = 10
LONGEST = 220  # letters in a summary, before it gets cut short
TOO_BIG = 2_000_000  # letters in the whole feed. The real one is far smaller.
PATIENCE = 15_000  # give up after this long (1000 is one second)
TRY_AGAIN = 30  # minutes to wait after it didn't work


def todays():
    """Today's headlines, or an empty list if they haven't come yet."""
    notes = safe_file.read(FILE)
    if notes.get("day") != habits.today():
        return []
    return whole_ones(notes)


def whole_ones(notes):
    return [s for s in safe_file.list_in(notes, "stories") if is_whole(s)]


def is_whole(story):
    parts = ("headline", "summary", "link")
    return isinstance(story, dict) and all(isinstance(story.get(p), str) for p in parts)


def is_day(text):
    try:
        return date.fromisoformat(text).isoformat() == text
    except (TypeError, ValueError):
        return False


def keep(stories):
    """Today's page. The one that was there goes to the old news first."""
    notes = safe_file.read(FILE)
    day = notes.get("day")
    if is_day(day) and day != habits.today() and whole_ones(notes):
        safe_file.write(OLD / f"{day}.json", {"day": day, "stories": whole_ones(notes)})
    safe_file.write(FILE, {"day": habits.today(), "stories": stories})


def stories_of(day):
    """The headlines of any day that he kept. Only that day's file is opened."""
    if day == habits.today():
        return todays()
    notes = safe_file.read(FILE)  # last night's page may still be there
    if notes.get("day") != day:
        notes = safe_file.read(OLD / f"{day}.json") if is_day(day) else {}
    return whole_ones(notes)


def days():
    """Every day that has a page, oldest first. Today is always one of them."""
    found = {file.stem for file in OLD.glob("*.json") if is_day(file.stem)}
    last = safe_file.read(FILE).get("day")
    if is_day(last):
        found.add(last)
    return sorted({day for day in found if day < habits.today()} | {habits.today()})


def was_announced():
    return bool(safe_file.read(FILE).get("announced"))


def mark_as_announced():
    safe_file.write(FILE, {**safe_file.read(FILE), "announced": True})


def read_feed(text):
    """Pick the first ten stories out of the feed. The BBC puts the top ones first."""
    if b"<!ENTITY" in text:
        return []  # a known trick for jamming programs. News never needs it.
    try:
        items = ET.fromstring(text).iter("item")
    except (ET.ParseError, ValueError, LookupError):
        return []
    stories = []
    for item in items:
        headline = tidy(item.findtext("title"))
        link = safe_link(item.findtext("link"))
        already = [story["headline"] for story in stories]
        if not headline or not link or headline in already:
            continue
        summary = shorten(tidy(item.findtext("description")))
        stories.append({"headline": headline, "summary": summary, "link": link})
        if len(stories) == HOW_MANY:
            break
    return stories


def tidy(words):
    return " ".join(unescape(words or "").split())


def shorten(words):
    if len(words) <= LONGEST:
        return words
    return words[:LONGEST].rsplit(" ", 1)[0] + "..."


def safe_link(address):
    """The story's address, if it really is on the BBC. Otherwise nothing."""
    url = QUrl((address or "").strip())
    host = url.host()
    on_the_bbc = any(host == site or host.endswith("." + site) for site in SITES)
    if url.scheme() != "https" or not on_the_bbc:
        return ""
    if any(part in url.path() for part in NOT_FOR_READING):
        return ""
    return url.toString().split("?")[0]  # the part after "?" only counts visitors


class PaperRound(QObject):
    """Goes to get the news, while the elephant carries on with his day."""

    came_back = Signal()  # with or without the news

    def __init__(self):
        super().__init__()
        self.internet = QNetworkAccessManager(self)
        self.reply = None
        self.failed_at = None

    def is_out(self):
        return self.reply is not None

    def should_go(self):
        waited = diary.minutes_since(self.failed_at)
        return waited is None or waited >= TRY_AGAIN

    def go(self):
        if self.is_out():
            return
        request = QNetworkRequest(QUrl(FEED))
        request.setTransferTimeout(PATIENCE)
        # Say as little as possible about who is asking
        request.setRawHeader(b"User-Agent", b"DesktopNewsReader/1.0")
        request.setRawHeader(b"Accept-Language", b"en")
        self.reply = self.internet.get(request)
        self.reply.downloadProgress.connect(self.check_size)
        self.reply.finished.connect(self.come_back)

    def check_size(self, so_far, _):
        if so_far > TOO_BIG and self.reply is not None:
            self.reply.abort()

    def come_back(self):
        reply, self.reply = self.reply, None
        stories = []
        if reply.error() == QNetworkReply.NetworkError.NoError:
            stories = read_feed(bytes(reply.readAll()))
        reply.deleteLater()
        if stories:
            self.failed_at = None
            keep(stories)
        else:
            self.failed_at = diary.now().isoformat()
        self.came_back.emit()
