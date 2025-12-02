"""-----------------------------------------------------------------------------------------------------------------------------------
TestResultsStatsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
Project imports
+++++++++++++'''
from Controller.ResultsStatsController import ResultsStatsController

class TestResultsStatsController(ResultsStatsController):
    def showResultsStatsWindow(self):
        try:
            df = self.resultsStatsManager.getTestResultsStats()
            self.view.populateTable(df)
            self.view.show()
        except:
            self.view.showNoAttemptsFoundError()
