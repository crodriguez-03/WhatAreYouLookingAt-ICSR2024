"""-----------------------------------------------------------------------------------------------------------------------------------
CircleWidget.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from PyQt6 import QtGui, QtWidgets
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QColor, QFont

class CircleWidget(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.radius = 50
        self.color = 'red'
        self.x = 0
        self.y = 0
        self.flag_numbers = False
        self.number = 0

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.setBrush(QtGui.QColor(self.color))
        painter.setPen(QtGui.QColor(self.color))

        # Drawing ellipse
        painter.drawEllipse(int(self.x - self.radius), int(self.y - self.radius), 2 * self.radius, 2 * self.radius)

        # Set pen color to black and increase the width for the cross
        pen = QtGui.QPen(QtGui.QColor('white'))
        pen.setWidth(3)  # Increase this value for a thicker line
        painter.setPen(pen)

        # Drawing cross in the middle of the ellipse
        line_length = 20
        if not self.flag_numbers:
            painter.drawLine(self.x, int(self.y - line_length / 2), self.x, int(self.y + line_length / 2))
            painter.drawLine(int(self.x - line_length / 2), self.y, int(self.x + line_length / 2), self.y)
        else:
            #flags = Qt.AlignmentFlag.AlignCenter | Qt.TextFlag.TextWordWrap
            font = QFont("Arial", 24)
            painter.setFont(font)
            painter.drawText(self.x, self.y, str(self.number))
        painter.end()

    def setCoordinates(self, x, y):
        # Sets the coordinates of the center of the ellipse and cross
        self.x = x
        self.y = y
