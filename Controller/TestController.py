"""-----------------------------------------------------------------------------------------------------------------------------------
TestController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import os


class TestController:
    def __init__(self, navigationController, testManager, testView):
        self.navigationController = navigationController
        self.testManager = testManager
        self.view = testView

        self.view.setController(self)

    def processNewPoint(self):
        self.testManager.processNewPoint()
        self.view.updateTestView()

    def showTestWindow(self):
        base_path = f"Experimental results/User results/{self.testManager.settings.userName}/Calibration/"

        if not os.path.exists(base_path):
            self.view.showNoAttemptsFoundError()
            return False

        self.testManager.resetTest()

        self.view.setNumCalibrationPoints(self.testManager.settings.numTestPoints)
        self.view.setNumCalibrationRounds(self.testManager.settings.numTestRounds)
        self.view.resetCalibration()
        self.view.show()

        return True
