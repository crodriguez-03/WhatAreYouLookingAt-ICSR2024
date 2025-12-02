"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6 import QtWidgets
import sys

'''++++++++++++
Project imports
++++++++++++'''
from Controller.TestResultsController import TestResultsController
from View.Views.TestResultsView import TestResultsView


class ResultsWindow(QtWidgets.QDialog):
    def __init__(self, ui):
        super().__init__()
        self.ui = ui
        self.ui.setupUi(self)
        self.controller = None

    def setController(self, controller):
        self.controller = controller
        self.ui.viewCSVFilesWithBetaButton.clicked.connect(self.controller.onViewCSVFilesWithBetaClicked)
        self.ui.viewTableWithBetaButton.clicked.connect(self.controller.onViewTableWithBetaClicked)
        self.ui.plotGraphWithBetaButton.clicked.connect(self.controller.onPlotGraphWithBetaClicked)
        self.ui.viewCSVFilesWithoutBetaButton.clicked.connect(self.controller.onViewCSVFilesWithoutBetaClicked)
        self.ui.viewTableWithoutBetaButton.clicked.connect(self.controller.onViewTableWithoutBetaClicked)
        self.ui.plotGraphWithoutBetaButton.clicked.connect(self.controller.onPlotGraphWithoutBetaClicked)
        self.ui.savedFramesButton.clicked.connect(self.controller.onSavedFramesButtonClicked)
        self.ui.exitButton.clicked.connect(self.controller.onExitButtonClicked)
        self.ui.attemptIDComboBox.currentIndexChanged.connect(self.controller.onAttemptIDComboBoxIndexChanged)

    def showNoAttemptsFoundError(self):
        QMessageBox.information(self, "Error", "No attempts found!\n")

    def closeEvent(self, event):
        self.controller.onExitButtonClicked()
        event.accept()  # Allow the window to close