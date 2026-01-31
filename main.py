import sys
import random
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QSizePolicy
from PyQt6.QtCore import Qt, QRectF
from PyQt6.QtGui import QPainter, QPen, QColor, QBrush
from PyQt6 import uic


class DrawingWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.circles = []
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.setMinimumSize(400, 300)

    def add_random_circle(self):
        w, h = self.width(), self.height()
        if w == 0 or h == 0:
            return
        radius = random.randint(10, min(w, h) // 3)
        x = random.randint(radius, w - radius)
        y = random.randint(radius, h - radius)
        self.circles.append((x, y, radius))
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        painter.fillRect(self.rect(), Qt.GlobalColor.black)

        pen = QPen(QColor("#FFFF00"))
        pen.setWidth(2)
        brush = QBrush(QColor("#FFFF00"))
        painter.setPen(pen)
        painter.setBrush(brush)

        for x, y, r in self.circles:
            painter.drawEllipse(QRectF(x - r, y - r, 2 * r, 2 * r))


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        uic.loadUi("UI.ui", self)

        self.pushButton = self.findChild(QPushButton, "pushButton")
        self.drawingArea = self.findChild(QWidget, "drawingArea")

        if not self.drawingArea:
            layout = self.findChild(QVBoxLayout, "mainLayout") or self.layout()
            if layout is None:
                layout = QVBoxLayout(self)
                self.setLayout(layout)
            self.drawingArea = DrawingWidget(self)
            layout.addWidget(self.drawingArea)
        else:
            parent = self.drawingArea.parent()
            layout = parent.layout() if parent else self.layout()
            if layout:
                idx = layout.indexOf(self.drawingArea)
                layout.removeWidget(self.drawingArea)
                self.drawingArea.deleteLater()
                self.drawingArea = DrawingWidget(self)

        self.pushButton.clicked.connect(self.drawingArea.add_random_circle)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())