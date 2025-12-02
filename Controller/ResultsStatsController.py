"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsStatsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from abc import ABC, abstractmethod


class ResultsStatsController(ABC):
    def __init__(self, navigationController, resultsStatsView, resultsStatsManager):
        self.navigationController = navigationController
        self.view = resultsStatsView
        self.view.setController(self)
        self.resultsStatsManager = resultsStatsManager

    def onExitButtonClicked(self):
        self.view.close()

    @abstractmethod
    def showResultsStatsWindow(self):
        pass
