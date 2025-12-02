"""-----------------------------------------------------------------------------------------------------------------------------------
CalibrationResultsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import os
import platform
import subprocess

'''+++++++++++++
Project imports
+++++++++++++'''
from Controller.ResultsController import ResultsController


class CalibrationResultsController(ResultsController):
    def showResultsWindow(self):
        # TODO: Es podria fer un get attempts
        ###
        base_path = f"Experimental results/User results/{self.resultsManager.settings.userName}/Calibration/"

        if not os.path.exists(base_path):
            self.view.showNoAttemptsFoundError()
            return

        attempts = [attemptID for attemptID in os.listdir(base_path) if os.path.isdir(os.path.join(base_path, attemptID))]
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

        '''
        predictedPxMeanVector = csvFileToNumpyArray()
        predictedPyMeanVector = csvFileToNumpyArray()
        predictedPxStdVector = csvFileToNumpyArray()
        predictedPyStdVector = csvFileToNumpyArray()

        attemptID = self.view.ui.attemptIDComboBox.currentText()
        
        filePath = self.resultsManager.getFilePath(attemptID, "Calibration", "Results")
        self.resultsManager.plotResults("Calibration results", filePath, "calibration_results",
                                        predictedPxMeanVector, predictedPyMeanVector,
                                        predictedPxStdVector, predictedPyStdVector,
                                        self.resultsManager.settings.numCalibrationPoints,
                                        self.CALIBRATION_POINTS, self.COLORS)
        '''


    def onViewCSVFilesWithoutBetaClicked(self):
        print("View CSV Files (without ß) clicked")

    def onViewTableWithoutBetaClicked(self):
        print("View Table (without ß) clicked")

    def onPlotGraphWithoutBetaClicked(self):
        print("Plot Graph (without ß) clicked")

    def onSavedFramesButtonClicked(self):
        print("Saved frames button clicked")

        currentAttempt = self.view.ui.attemptIDComboBox.currentText()

        path_to_open = f"Experimental results/User results/{self.resultsManager.settings.userName}/Calibration/{currentAttempt}/Frames"

        if platform.system() == "Darwin":  # macOS
            subprocess.Popen(["open", "-R", path_to_open])
        elif platform.system() == "Linux":  # Ubuntu
            subprocess.Popen(["xdg-open", path_to_open])