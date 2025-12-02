"""-----------------------------------------------------------------------------------------------------------------------------------
CalibrationWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
from PyQt6.QtCore import Qt
from PyQt6 import QtWidgets, QtGui
from PyQt6.QtWidgets import QMessageBox

'''++++++++++++
Project imports
++++++++++++'''
from View.Views.CalibrationView import CalibrationView
from View.Views.CircleWidget import CircleWidget


class CalibrationWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = CalibrationView()
        self.ui.setupUi(self)

        self.controller = None

        self.numCalibrationRounds = 0
        self.numCalibrationPoints = 0

        self.circleWidget = CircleWidget(self)

        self.left_pos = 0
        self.up_pos = 0
        self.right_pos = 0
        self.down_pos = 0
        self.centerX_pos = 0
        self.centerY_pos = 0

        self.x_pos = []
        self.y_pos = []

        self.calibrationRound = 0
        self.pos_iterator = 0

    def setController(self, controller):
        self.controller = controller

    def keyPressEvent(self, event: QtGui.QKeyEvent):
        if event.key() == Qt.Key.Key_Space:
            self.controller.processNewPoint()

        super().keyPressEvent(event)

    def resizeEvent(self, event):
        # Update the position of the circle when the window is resized
        self.circleWidget.setGeometry(0, 0, self.width(), self.height())

    def _updateCirclePosition(self):
        self.left_pos = self.circleWidget.radius
        self.up_pos = self.circleWidget.radius
        self.right_pos = self.width() - self.circleWidget.radius
        self.down_pos = self.height() - self.circleWidget.radius
        self.centerX_pos = (self.width() // 2)
        self.centerY_pos = (self.height() // 2) - int(self.height() * 0.05)

        self.x_pos = [self.left_pos, self.right_pos, self.centerX_pos, self.right_pos, self.left_pos, self.centerX_pos,
                      self.right_pos, self.left_pos, self.centerX_pos]
        self.y_pos = [self.up_pos, self.centerY_pos, self.down_pos, self.up_pos, self.centerY_pos, self.up_pos,
                      self.down_pos, self.down_pos, self.centerY_pos]

        self.circleWidget.setCoordinates(self.x_pos[self.pos_iterator], self.y_pos[self.pos_iterator])
        self.circleWidget.update()

    def _showCalibrationCompletedMessage(self):
        QMessageBox.information(self, "Notification", "Calibration completed successfully!")

    def updateCalibrationView(self):
        if self.pos_iterator < (self.numCalibrationPoints - 1):
            self.pos_iterator += 1
            self._updateCirclePosition()
        else:
            self.calibrationRound += 1

            if self.calibrationRound < self.numCalibrationRounds:
                self.pos_iterator = 0
                self._updateCirclePosition()
            else:
                self.close()
                self._showCalibrationCompletedMessage()

    def resetCalibration(self):
        self.calibrationRound = 0
        self.pos_iterator = 0
        self._updateCirclePosition()

    def setNumCalibrationPoints(self, numCalibrationPoints):
        self.numCalibrationPoints = numCalibrationPoints

    def setNumCalibrationRounds(self, numCalibrationRounds):
        self.numCalibrationRounds = numCalibrationRounds
