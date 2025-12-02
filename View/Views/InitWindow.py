"""-----------------------------------------------------------------------------------------------------------------------------------
InitWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''++++++++++++
External imports
++++++++++++'''
from PyQt6.QtCore import Qt
from PyQt6 import QtWidgets, QtGui
from PyQt6.QtGui import QGuiApplication
import sys

'''++++++++++++
Project imports
++++++++++++'''
from Controller.InitController import InitController
from View.Views.InitView import InitView


class InitWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = InitView()
        self.ui.setupUi(self)
        self.center()

        self.controller = None

    def setController(self, controller):
        self.controller = controller
        self.ui.startButton.clicked.connect(self.controller.onStartButtonClicked)

    def getUserName(self):
        return self.ui.nameLineEdit.text()

    def checkIfStartButtonHasFocus(self):
        return self.ui.startButton.hasFocus()

    def keyPressEvent(self, event: QtGui.QKeyEvent):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.checkIfStartButtonHasFocus():
                self.controller.onStartButtonClicked()

        super().keyPressEvent(event)

    def center(self):
        # Get the center of the screen
        screen_geo = QGuiApplication.primaryScreen().geometry()
        x = int((screen_geo.width() - self.width()) / 2)
        y = int((screen_geo.height() - self.height()) / 2)
        self.move(x, y)


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    initView = InitWindow()
    controller = InitController(initView)
    initView.show()
    sys.exit(app.exec())
