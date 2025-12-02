"""-----------------------------------------------------------------------------------------------------------------------------------
CalibrationController.py
-----------------------------------------------------------------------------------------------------------------------------------"""


class CalibrationController:
    def __init__(self, navigationController, calibrationManager, calibrationView):
        self.navigationController = navigationController
        self.calibrationManager = calibrationManager
        self.view = calibrationView

        self.view.setController(self)

    def processNewPoint(self):
        self.calibrationManager.processNewPoint()
        self.view.updateCalibrationView()

    def showCalibrationWindow(self):
        self.calibrationManager.resetCalibration()

        self.view.setNumCalibrationPoints(self.calibrationManager.settings.numCalibrationPoints)
        self.view.setNumCalibrationRounds(self.calibrationManager.settings.numCalibrationRounds)
        self.view.resetCalibration()
        self.view.show()
