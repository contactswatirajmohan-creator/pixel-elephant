from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QApplication, QWidget

from mac_desktop import send_to_desktop


class Pet(QWidget):
    def __init__(self):
        super().__init__()
        self.colour = "tomato"
        self.grab_point = None
        self.setFixedSize(120, 120)
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(20, 20, 80, 80, QColor(self.colour))

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.grab_point = event.position().toPoint()
        if event.button() == Qt.MouseButton.RightButton:
            QApplication.quit()

    def mouseMoveEvent(self, event):
        if self.grab_point is not None:
            self.move(event.globalPosition().toPoint() - self.grab_point)

    def mouseReleaseEvent(self, event):
        self.grab_point = None

    def mouseDoubleClickEvent(self, event):
        if self.colour == "tomato":
            self.colour = "gold"
        else:
            self.colour = "tomato"
        self.update()
        print("Double click! I am now", self.colour)


app = QApplication([])
pet = Pet()
pet.show()
send_to_desktop(pet)
app.exec()
