"""-----------------------------------------------------------------------------------------------------------------------------------
SettingsController.py
-----------------------------------------------------------------------------------------------------------------------------------"""


class SettingsController:
    def __init__(self, navigationController, settingsView, settings):
        self.navigationController = navigationController
        self.view = settingsView
        self.view.setController(self)
        self.settings = settings

    def onCancelButtonClicked(self):
        self.view.reject()

    def onSaveButtonClicked(self):
        if self.view.askIfUserWantsToSaveSettings():
            self.settings.updateSettings(self.view.getUserName(),
                                         self.view.getNumCalibrationPoints(),
                                         self.view.getNumTestPoints(),
                                         self.view.getNumSamplesPerPoint(),
                                         self.view.getNumCalibrationRounds(),
                                         self.view.getNumTestRounds(),
                                         self.view.getDistanceToScreen(),
                                         self.view.getScreen(),
                                         self.view.getCamera(),
                                         self.view.getPredictionMethod())

            self.view.accept()

    def showSettingsWindow(self):
        self.view.showCurrentSettings(self.settings.userName, str(self.settings.numCalibrationPoints),
                                      str(self.settings.numTestPoints),
                                      self.settings.numSamplesPerPoint, self.settings.numCalibrationRounds,
                                      self.settings.numTestRounds,
                                      self.settings.distanceToScreen, self.settings.screen, self.settings.camera,
                                      self.settings.predictionMethod)

        self.view.exec()
