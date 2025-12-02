"""-----------------------------------------------------------------------------------------------------------------------------------
SettingsWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMessageBox

'''++++++++++++
Project imports
++++++++++++'''
from View.Views.SettingsView import SettingsView


class SettingsWindow(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()

        self.ui = SettingsView()
        self.ui.setupUi(self)

        self.controller = None

    def setController(self, controller):
        self.controller = controller
        self.ui.cancelButton.clicked.connect(self.controller.onCancelButtonClicked)
        self.ui.saveButton.clicked.connect(self.controller.onSaveButtonClicked)

    getUserName = lambda self: self.ui.nameComboBox.currentText()
    getNumCalibrationPoints = lambda self: int(self.ui.numCalibrationPointsComboBox.currentText())
    getNumTestPoints = lambda self: int(self.ui.numTestPointsComboBox.currentText())
    getNumSamplesPerPoint = lambda self: self.ui.numSamplesPerPointComboBox.value()
    getNumCalibrationRounds = lambda self: self.ui.numCalibrationRoundsComboBox.value()
    getNumTestRounds = lambda self: self.ui.numTestRoundsComboBox.value()
    getDistanceToScreen = lambda self: self.ui.distanceToScreenComboBox.currentText()
    getScreen = lambda self: self.ui.screenComboBox.currentText()
    getCamera = lambda self: self.ui.cameraComboBox.currentText()
    getPredictionMethod = lambda self: self.ui.predictionMethodComboBox.currentText()

    def askIfUserWantsToSaveSettings(self):
        reply = QMessageBox.question(self, 'Exit', "Are you sure you want to save the current settings?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        return reply == QMessageBox.StandardButton.Yes

    def showCurrentUserName(self, userName):
        index = self.ui.nameComboBox.findText(userName)

        if index != -1:
            self.ui.nameComboBox.setCurrentIndex(index)
        else:
            self.ui.nameComboBox.addItem(userName)
            self.ui.nameComboBox.setCurrentText(userName)

    def showCurrentNumCalibrationPoints(self, numCalibrationPoints):
        index = self.ui.numCalibrationPointsComboBox.findText(numCalibrationPoints)
        self.ui.numCalibrationPointsComboBox.setCurrentIndex(index)

    def showCurrentNumTestPoints(self, numTestPoints):
        index = self.ui.numTestPointsComboBox.findText(numTestPoints)
        self.ui.numTestPointsComboBox.setCurrentIndex(index)

    def showCurrentNumSamplesPerPoint(self, numSamplesPerPoint):
        self.ui.numSamplesPerPointComboBox.setValue(numSamplesPerPoint)

    def showCurrentNumCalibrationRounds(self, numCalibrationRounds):
        self.ui.numCalibrationRoundsComboBox.setValue(numCalibrationRounds)

    def showCurrentNumTestRounds(self, numTestRounds):
        self.ui.numTestRoundsComboBox.setValue(numTestRounds)

    def showCurrentDistanceToScreen(self, distanceToScreen):
        index = self.ui.distanceToScreenComboBox.findText(distanceToScreen)
        self.ui.distanceToScreenComboBox.setCurrentIndex(index)

    def showCurrentScreen(self, screen):
        index = self.ui.screenComboBox.findText(screen)
        self.ui.screenComboBox.setCurrentIndex(index)

    def showCurrentCamera(self, camera):
        index = self.ui.cameraComboBox.findText(camera)
        self.ui.cameraComboBox.setCurrentIndex(index)

    def showCurrentPredictionMethod(self, predictionMethod):
        index = self.ui.predictionMethodComboBox.findText(predictionMethod)
        self.ui.predictionMethodComboBox.setCurrentIndex(index)

    def showCurrentSettings(self, userName, numCalibrationPoints, numTestPoints, numSamplesPerPoint,
                            numCalibrationRounds, numTestRounds, distanceToScreen, screen, camera, predictionMethod):
        self.showCurrentUserName(userName)
        self.showCurrentNumCalibrationPoints(numCalibrationPoints)
        self.showCurrentNumTestPoints(numTestPoints)
        self.showCurrentNumSamplesPerPoint(numSamplesPerPoint)
        self.showCurrentNumCalibrationRounds(numCalibrationRounds)
        self.showCurrentNumTestRounds(numTestRounds)
        self.showCurrentDistanceToScreen(distanceToScreen)
        self.showCurrentScreen(screen)
        self.showCurrentCamera(camera)
        self.showCurrentPredictionMethod(predictionMethod)