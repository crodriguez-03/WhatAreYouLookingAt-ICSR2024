"""-----------------------------------------------------------------------------------------------------------------------------------
TestResultsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""
import os

'''+++++++++++++
Project imports
+++++++++++++'''
from Controller.ResultsController import ResultsController


class TestResultsController(ResultsController):
    def showResultsWindow(self):
        # TODO: Es podria fer un get attempts
        ###
        base_path = f"Experimental results/User results/{self.resultsManager.settings.userName}/Test/"

        if not os.path.exists(base_path):
            self.view.showNoAttemptsFoundError()
            return

        attempts = [attemptID for attemptID in os.listdir(base_path) if
                    os.path.isdir(os.path.join(base_path, attemptID))]
        ###

        for attempt in attempts:
            self.view.ui.attemptIDComboBox.addItem(attempt)

        self.view.exec()

    def onViewCSVFilesWithBetaClicked(self):
        print("View CSV Files (with ß) clicked")

    def onViewTableWithBetaClicked(self):
        print("View Table (with ß) clicked")

    def onPlotGraphWithBetaClicked(self):
        print("Plot Graph (with ß) clicked")

    def onViewCSVFilesWithoutBetaClicked(self):
        print("View CSV Files (without ß) clicked")

    def onViewTableWithoutBetaClicked(self):
        print("View Table (without ß) clicked")

    def onPlotGraphWithoutBetaClicked(self):
        print("Plot Graph (without ß) clicked")

    def onSavedFramesButtonClicked(self):
        print("Saved frames button clicked")