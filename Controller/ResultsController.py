"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from abc import abstractmethod, ABC


class ResultsController(ABC):
    def __init__(self, navigationController, resultsManager, resultsView):
        self.navigationController = navigationController
        self.resultsManager = resultsManager
        self.view = resultsView
        self.view.setController(self)

    @abstractmethod
    def showResultsWindow(self):
        pass

    def onAttemptIDComboBoxIndexChanged(self):
        print("Combo box option selected")

    def onExitButtonClicked(self):
        # Remove all the items in the combo box before closing the window
        self.view.ui.attemptIDComboBox.clear()
        self.view.close()

    @abstractmethod
    def onViewCSVFilesWithBetaClicked(self):
        pass

    @abstractmethod
    def onViewTableWithBetaClicked(self):
        pass

    @abstractmethod
    def onPlotGraphWithBetaClicked(self):
        pass

    @abstractmethod
    def onViewCSVFilesWithoutBetaClicked(self):
        pass

    @abstractmethod
    def onViewTableWithoutBetaClicked(self):
        pass

    @abstractmethod
    def onPlotGraphWithoutBetaClicked(self):
        pass

    @abstractmethod
    def onSavedFramesButtonClicked(self):
        pass
