"""-----------------------------------------------------------------------------------------------------------------------------------
MenuWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import sys
from PyQt6 import QtWidgets
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QMessageBox

'''++++++++++++
Project imports
++++++++++++'''
from View.Views.MenuView import MenuView


class MenuWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = MenuView()
        self.ui.setupUi(self)

        self.controller = None

    def setController(self, controller):
        self.controller = controller
        self.ui.settingsButton.clicked.connect(self.controller.onSettingsButtonClicked)
        self.ui.savedFramesButton.clicked.connect(self.controller.onSavedFramesButtonClicked)
        self.ui.liveCamButton.clicked.connect(self.controller.onLiveCamButtonClicked)
        self.ui.exitButton.clicked.connect(self.controller.onExitButtonClicked)
        self.ui.calibrationButton.clicked.connect(self.controller.onCalibrationButtonClicked)
        self.ui.calibrationResultsButton.clicked.connect(self.controller.onCalibrationResultsButtonClicked)
        self.ui.calibrationStatsButton.clicked.connect(self.controller.onCalibrationStatsButtonClicked)
        self.ui.testButton.clicked.connect(self.controller.onTestButtonClicked)
        self.ui.testResultsButton.clicked.connect(self.controller.onTestResultsButtonClicked)
        self.ui.testStatsButton.clicked.connect(self.controller.onTestStatsButtonClicked)

    def checkIfSettingsButtonHasFocus(self):
        return self.ui.settingsButton.hasFocus()

    def checkIfSavedFramesButtonHasFocus(self):
        return self.ui.savedFramesButton.hasFocus()

    def checkIfLiveCamButtonHasFocus(self):
        return self.ui.liveCamButton.hasFocus()

    def checkIfExitButtonHasFocus(self):
        return self.ui.exitButton.hasFocus()

    def checkIfCalibrationButtonHasFocus(self):
        return self.ui.calibrationButton.hasFocus()

    def checkIfCalibrationResultsButtonHasFocus(self):
        return self.ui.calibrationResultsButton.hasFocus()

    def checkIfCalibrationStatsButtonHasFocus(self):
        return self.ui.calibrationStatsButton.hasFocus()

    def checkIfTestButtonHasFocus(self):
        return self.ui.testButton.hasFocus()

    def checkIfTestResultsButtonHasFocus(self):
        return self.ui.testResultsButton.hasFocus()

    def checkIfTestStatsButtonHasFocus(self):
        return self.ui.testStatsButton.hasFocus()

    def askIfUserWantsToExit(self):
        reply = QMessageBox.question(self, 'Exit', "Are you sure you want to exit?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return reply == QMessageBox.StandardButton.Yes

    def showNoAttemptsFoundError(self):
        QMessageBox.information(self, "Error", "No attempts found!\n")

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return or event.key() == Qt.Key.Key_Enter:
            if self.checkIfSettingsButtonHasFocus():
                self.controller.onSettingsButtonClicked()
            if self.checkIfSavedFramesButtonHasFocus():
                self.controller.onSavedFramesButtonClicked()
            elif self.checkIfLiveCamButtonHasFocus():
                self.controller.onLiveCamButtonClicked()
            elif self.checkIfExitButtonHasFocus():
                self.controller.onExitButtonClicked()
            elif self.checkIfCalibrationButtonHasFocus():
                self.controller.onCalibrationButtonClicked()
            elif self.checkIfCalibrationResultsButtonHasFocus():
                self.controller.onCalibrationResultsButtonClicked()
            elif self.checkIfCalibrationStatsButtonHasFocus():
                self.controller.onCalibrationStatsButtonClicked()
            elif self.checkIfTestButtonHasFocus():
                self.controller.onTestButtonClicked()
            elif self.checkIfTestResultsButtonHasFocus():
                self.controller.onTestResultsButtonClicked()
            elif self.checkIfTestStatsButtonHasFocus():
                self.controller.onTestStatsButtonClicked()


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    menuView = MenuWindow()
    # controller = MenuController(menuView)
    menuView.show()
    sys.exit(app.exec())
