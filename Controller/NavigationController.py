"""-----------------------------------------------------------------------------------------------------------------------------------
NavigationController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import sys
from PyQt6.QtCore import QObject
from PyQt6 import QtWidgets
from PyQt6 import QtGui


class NavigationController(QObject):
    def __init__(self):
        super(NavigationController, self).__init__()

        self.app = QtWidgets.QApplication(sys.argv)
        self.app.setApplicationName("Gaze Estimation Algorithm")
        self.app.setWindowIcon(QtGui.QIcon('View/Views/Media/icon-non-transparent.png'))

        self.initController = None
        self.menuController = None
        self.calibrationController = None
        self.testController = None
        self.calibrationResultsController = None
        self.testResultsController = None
        self.settingsController = None
        self.calibrationResultsStatsController = None
        self.testResultsStatsController = None

    def setControllers(self, initController, menuController, calibrationController, testController,
                       calibrationResultsController, testResultsController, calibrationResultsStatsController,
                       testResultsStatsController, settingsController):
        self.initController = initController
        self.menuController = menuController
        self.calibrationController = calibrationController
        self.testController = testController
        self.calibrationResultsController = calibrationResultsController
        self.testResultsController = testResultsController
        self.calibrationResultsStatsController = calibrationResultsStatsController
        self.testResultsStatsController = testResultsStatsController
        self.settingsController = settingsController

    def showInitWindow(self):
        self.initController.showInitWindow()

    def showMenuWindow(self):
        self.menuController.showMenuWindow()

    def showCalibrationWindow(self):
        self.calibrationController.showCalibrationWindow()
        self.calibrationController.calibrationManager.setAttemptID()

    def showTestWindow(self):
        if self.testController.showTestWindow():
            self.testController.testManager.setAttemptID()

    def showCalibrationResultsWindow(self):
        self.calibrationResultsController.showResultsWindow()

    def showTestResultsWindow(self):
        self.testResultsController.showResultsWindow()

    def showCalibrationResultsStatsWindow(self):
        self.calibrationResultsStatsController.showResultsStatsWindow()

    def showTestResultsStatsWindow(self):
        self.testResultsStatsController.showResultsStatsWindow()

    def showSettingsWindow(self):
        self.settingsController.showSettingsWindow()

    def exit(self):
        sys.exit(self.app.exec())
