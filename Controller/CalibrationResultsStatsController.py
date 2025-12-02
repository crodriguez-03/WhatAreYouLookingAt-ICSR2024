"""-----------------------------------------------------------------------------------------------------------------------------------
CalibrationResultsStatsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
Project imports
+++++++++++++'''
from Controller.ResultsStatsController import ResultsStatsController


class CalibrationResultsStatsController(ResultsStatsController):
    def showResultsStatsWindow(self):
        try:
            df = self.resultsStatsManager.getCalibrationResultsStats()
            self.view.populateTable(df)
            self.view.show()
        except:
            self.view.showNoAttemptsFoundError()
