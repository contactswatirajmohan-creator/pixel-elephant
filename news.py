"""Fetches ten world headlines a day from BBC News, and keeps them until tomorrow."""

import xml.etree.ElementTree as ET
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
    return [s for s in safe_file.list_in(notes, "stories") if is_whole(s)]


def is_whole(story):
    parts = ("headline", "summary", "link")
    return isinstance(story, dict) and all(isinstance(story.get(p), str) for p in parts)


def keep(stories):
    safe_file.write(FILE, {"day": habits.today(), "stories": stories})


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


def shorten(words, longest=LONGEST):
    if len(words) <= longest:
        return words
    return words[:longest].rsplit(" ", 1)[0] + "..."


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
