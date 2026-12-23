"""Makes 'Find my elephant', the icon for your Dock. Run it once."""

import plistlib
import shlex
import subprocess
import sys
import tempfile
from pathlib import Path

from PySide6.QtCore import QRectF, Qt
from PySide6.QtGui import QColor, QImage, QPainter

from elephant_art import COLOURS, FRAMES

HERE = Path(__file__).resolve().parent
APP = HERE / "Find my elephant.app"
BACKGROUND = QColor("#fdf8ec")


def draw_icon(size):
    """The elephant on a rounded square, drawn at any size."""
    image = QImage(size, size, QImage.Format.Format_ARGB32)
    image.fill(Qt.GlobalColor.transparent)
    painter = QPainter(image)
    painter.scale(size / 1024, size / 1024)  # from here on, pretend it is 1024 wide

    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(BACKGROUND)
    painter.drawRoundedRect(QRectF(100, 100, 824, 824), 185, 185)

    painter.setRenderHint(QPainter.RenderHint.Antialiasing, False)
    pixel = 22
    corner = (1024 - 32 * pixel) // 2
    for y, row in enumerate(FRAMES["stand"]):
        for x, letter in enumerate(row):
            if letter != ".":
                painter.fillRect(
                    corner + x * pixel,
                    corner - 20 + y * pixel,
                    pixel,
                    pixel,
                    QColor(COLOURS[letter]),
                )
    painter.end()
    return image


def make_icon(file):
    """macOS wants the same picture in ten sizes, packed into one file."""
    with tempfile.TemporaryDirectory() as folder:
        pictures = Path(folder) / "elephant.iconset"
        pictures.mkdir()
        for size in (16, 32, 128, 256, 512):
            draw_icon(size).save(str(pictures / f"icon_{size}x{size}.png"))
            draw_icon(size * 2).save(str(pictures / f"icon_{size}x{size}@2x.png"))
        subprocess.run(
            ["iconutil", "-c", "icns", str(pictures), "-o", str(file)], check=True
        )


def make_app():
    """A Mac app is only a folder with these three things inside."""
    contents = APP / "Contents"
    (contents / "MacOS").mkdir(parents=True, exist_ok=True)
    (contents / "Resources").mkdir(exist_ok=True)

    # 1. A label that tells macOS what this is
    label = {
        "CFBundleName": "Find my elephant",
        "CFBundleIdentifier": "pixel-elephant.find",
        "CFBundlePackageType": "APPL",
        "CFBundleVersion": "1",
        "CFBundleExecutable": "find",
        "CFBundleIconFile": "elephant",
        "LSUIElement": True,
        "LSArchitecturePriority": ["arm64", "x86_64"],
    }
    (contents / "Info.plist").write_bytes(plistlib.dumps(label))

    # 2. The one thing it does: start the elephant, and ask it to show itself
    python = shlex.quote(sys.executable)
    folder = shlex.quote(str(HERE))
    find = contents / "MacOS" / "find"
    find.write_text(
        "#!/bin/sh\n"
        f"cd {folder} || exit 1\n"
        f"nohup {python} elephant.py find >> elephant.log 2>&1 &\n"
    )
    find.chmod(0o755)

    # 3. Its picture
    make_icon(contents / "Resources" / "elephant.icns")
    print("Made", APP)


if __name__ == "__main__":
    make_app()
