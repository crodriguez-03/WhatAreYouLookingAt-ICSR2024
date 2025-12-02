"""-----------------------------------------------------------------------------------------------------------------------------------
TestWindow.py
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


class TestWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.ui = CalibrationView()
        self.ui.setupUi(self)

        self.controller = None

        self.numCalibrationRounds = 0
        self.numCalibrationPoints = 0

        self.calibrationRound = 0
        self.pos_iterator = 0

        self.circleWidget = CircleWidget(self)

        self._updateScreenPositions()

        self.x_pos = [self.left_pos, self.left_pos, self.right_pos, self.right_pos,
                      self.circleWidget.radius, self.width() - self.circleWidget.radius,
                      self.width() - self.circleWidget.radius, self.circleWidget.radius]
        self.y_pos = [self.down_pos, self.up_pos, self.up_pos, self.down_pos,
                      self.circleWidget.radius, self.circleWidget.radius,
                      self.height() - self.circleWidget.radius, self.height() - self.circleWidget.radius]

    def setController(self, controller):
        self.controller = controller

    def keyPressEvent(self, event: QtGui.QKeyEvent):
        if event.key() == Qt.Key.Key_Space:
            self.controller.processNewPoint()

        super().keyPressEvent(event)

    def resizeEvent(self, event):
        # Update the position of the circle when the window is resized
        self.circleWidget.setGeometry(0, 0, self.width(), self.height())

    def _updateScreenPositions(self):
        self.left_pos = self.width() // 4
        self.up_pos = self.height() // 4
        self.right_pos = self.width() - (self.width() // 4)
        self.down_pos = self.height() - (self.height() // 4)

    def _updateCirclePosition(self):
        self._updateScreenPositions()

        self.x_pos = [self.left_pos, self.left_pos, self.right_pos, self.right_pos,
                      self.circleWidget.radius, self.width() - self.circleWidget.radius,
                      self.width() - self.circleWidget.radius, self.circleWidget.radius]
        self.y_pos = [self.down_pos, self.up_pos, self.up_pos, self.down_pos,
                      self.circleWidget.radius, self.circleWidget.radius,
                      self.height() - self.circleWidget.radius, self.height() - self.circleWidget.radius]

        self.circleWidget.setCoordinates(self.x_pos[self.pos_iterator], self.y_pos[self.pos_iterator])
        self.circleWidget.update()

    def _deleteCircleWidgets(self):
        for widget in self.circleWidgets:
            widget.setParent(None)  # Unparent the widget
            widget.deleteLater()  # Schedule the widget for deletion
        self.circleWidgets.clear()  # Clear the list

    def _showCalibrationCompletedMessage(self):
        QMessageBox.information(self, "Notification", "Test completed successfully!")

    def updateTestView(self):
        if self.pos_iterator < (self.numCalibrationPoints - 1):
            self.pos_iterator += 1
            self._updateCirclePosition()
        else:
            self.calibrationRound += 1

            if self.calibrationRound < self.numCalibrationRounds:
                if self.calibrationRound == 1:
                    # Clear the screen
                    self._deleteCircleWidgets()
                self.pos_iterator = 0
                self._updateCirclePosition()
            else:
                self.close()
                self._showCalibrationCompletedMessage()

    def resetCalibration(self):
        self.calibrationRound = 0
        self.pos_iterator = 0
        self._updateCirclePosition()

        self.circleWidgets = []
        for i in range(0, self.numCalibrationPoints):
            circleWidget = CircleWidget(self)
            circleWidget.setGeometry(0, 0, self.width(), self.height())
            circleWidget.setCoordinates(self.x_pos[i], self.y_pos[i])
            circleWidget.flag_numbers = True
            circleWidget.number = i
            circleWidget.update()
            self.circleWidgets.append(circleWidget)

    def setNumCalibrationPoints(self, numCalibrationPoints):
        self.numCalibrationPoints = numCalibrationPoints

    def setNumCalibrationRounds(self, numCalibrationRounds):
        self.numCalibrationRounds = numCalibrationRounds

    def showNoAttemptsFoundError(self):
        QMessageBox.information(self, "Error", "Please, run a calibration first.")
