"""How the Dock icon gets the attention of an elephant that is already out."""

from PySide6.QtNetwork import QLocalServer, QLocalSocket

import diary

BELL = str(diary.FOLDER / "doorbell")


def ring():
    """Press the bell. Returns False if nobody is listening."""
    visitor = QLocalSocket()
    visitor.connectToServer(BELL)
    return visitor.waitForConnected(1000)


def listen(answer):
    """Call answer() each time the bell rings."""
    QLocalServer.removeServer(BELL)  # a crash can leave an old bell behind
    bell = QLocalServer()

    def someone_rang():
        bell.nextPendingConnection().close()
        answer()

    bell.newConnection.connect(someone_rang)
    bell.listen(BELL)
    return bell
