"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsStatsManager.py
-----------------------------------------------------------------------------------------------------------------------------------"""


class ResultsStatsManager:
    def __init__(self, resultsStatsDAO):
        self.resultsStatsDAO = resultsStatsDAO

    def getCalibrationResultsStats(self):
        return self.resultsStatsDAO.getCalibrationResultsStats()

    def getTestResultsStats(self):
        return self.resultsStatsDAO.getTestResultsStats()

    def addNewCalibrationResultsStats(self, attemptID, settings):
        self.resultsStatsDAO.addNewCalibrationResultsStats(attemptID, settings)

    def addNewTestResultsStats(self, attemptID, settings):
        self.resultsStatsDAO.addNewTestResultsStats(attemptID, settings)
