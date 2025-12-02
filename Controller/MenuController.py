"""-----------------------------------------------------------------------------------------------------------------------------------
MenuController.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import os
import subprocess
import platform


class MenuController:
    def __init__(self, navigationController, menuView):
        self.navigationController = navigationController
        self.view = menuView
        self.view.setController(self)

    def onSettingsButtonClicked(self):
        self.navigationController.showSettingsWindow()

    def onSavedFramesButtonClicked(self):
        path_to_open = "Experimental results/User results"

        if os.path.exists(path_to_open):
            os_type = platform.system()

            if os_type == "Darwin":  # macOS
                subprocess.Popen(["open", "-R", path_to_open])
            elif os_type == "Linux":  # Ubuntu
                subprocess.Popen(["xdg-open", path_to_open])
        else:
            self.view.showNoAttemptsFoundError()

    def onLiveCamButtonClicked(self):
        print("Live Cam button pressed")

    def onExitButtonClicked(self):
        if self.view.askIfUserWantsToExit():
            self.view.close()

    def onCalibrationButtonClicked(self):
        self.navigationController.showCalibrationWindow()

    def onCalibrationResultsButtonClicked(self):
        self.navigationController.showCalibrationResultsWindow()

    def onCalibrationStatsButtonClicked(self):
        self.navigationController.showCalibrationResultsStatsWindow()

    def onTestButtonClicked(self):
        self.navigationController.showTestWindow()

    def onTestResultsButtonClicked(self):
        self.navigationController.showTestResultsWindow()

    def onTestStatsButtonClicked(self):
        self.navigationController.showTestResultsStatsWindow()

    def showMenuWindow(self):
        self.view.show()
