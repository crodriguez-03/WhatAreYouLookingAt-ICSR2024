"""-----------------------------------------------------------------------------------------------------------------------------------
Settings.py
-----------------------------------------------------------------------------------------------------------------------------------"""


class Settings:
    def __init__(self):
        self.userName = None
        self.numCalibrationPoints = 9
        self.numTestPoints = 8
        self.numSamplesPerPoint = 5
        self.numCalibrationRounds = 2
        self.numTestRounds = 2
        self.distanceToScreen = "45"
        self.screen = "Carla's (14-inch screen)"
        self.camera = "webcam"
        self.predictionMethod = "multiple linear regression"

    def setUserName(self, userName):
        self.userName = userName

    def updateSettings(self, userName, numCalibrationPoints, numTestPoints, numSamplesPerPoint, numCalibrationRounds,
                       numTestRounds,
                       distanceToScreen, screen, camera, predictionMethod):
        self.userName = userName
        self.numCalibrationPoints = numCalibrationPoints
        self.numTestPoints = numTestPoints
        self.numSamplesPerPoint = numSamplesPerPoint
        self.numCalibrationRounds = numCalibrationRounds
        self.numTestRounds = numTestRounds
        self.distanceToScreen = distanceToScreen
        self.screen = screen
        self.camera = camera
        self.predictionMethod = predictionMethod
