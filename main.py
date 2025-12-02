"""-----------------------------------------------------------------------------------------------------------------------------------
main.py
-----------------------------------------------------------------------------------------------------------------------------------"""
import traceback

'''++++++++++++
Project imports
++++++++++++'''
from Controller.CalibrationController import CalibrationController
from Controller.CalibrationResultsController import CalibrationResultsController
from Controller.InitController import InitController
from Controller.MenuController import MenuController
from Controller.NavigationController import NavigationController
from Controller.SettingsController import SettingsController
from Controller.TestController import TestController
from Controller.TestResultsController import TestResultsController
from Controller.TestResultsStatsController import TestResultsStatsController
from Model.business.CalibrationManager import CalibrationManager
from Model.business.TestManager import TestManager
from Model.business.GazePredictor import GazePredictor
from Model.business.WebcamImage import WebcamImage
from Model.business.Settings import Settings
from Model.persistence.ResultsDAO import ResultsDAO
from View.Views.ResultsStatsWindow import ResultsStatsWindow
from View.Views.CalibrationResultsView import CalibrationResultsView
from View.Views.CalibrationWindow import CalibrationWindow
from View.Views.InitWindow import InitWindow
from View.Views.MenuWindow import MenuWindow
from View.Views.ResultsWindow import ResultsWindow
from View.Views.SettingsWindow import SettingsWindow
from View.Views.TestResultsView import TestResultsView
from View.Views.TestWindow import TestWindow
from Controller.CalibrationResultsStatsController import CalibrationResultsStatsController
from Model.business.LaTeXManager import LaTeXManager
from Model.business.TextToSpeech import TextToSpeech
from Model.business.ResultsManager import ResultsManager
from Model.business.ResultsStatsManager import ResultsStatsManager
from Model.persistence.ResultsStatsDAO import ResultsStatsDAO
from View.Views.ResultsStatsView import ResultsStatsView


def main():
    try:
        # Controlador principal
        navigationController = NavigationController()

        # Vistes
        initView = InitWindow()
        menuView = MenuWindow()
        calibrationView = CalibrationWindow()
        testView = TestWindow()
        calibrationResultsView = ResultsWindow(CalibrationResultsView())
        testResultsView = ResultsWindow(TestResultsView())
        settingsView = SettingsWindow()
        calibrationResultsStatsView = ResultsStatsWindow(ResultsStatsView("Calibration results stats"))
        testResultsStatsView = ResultsStatsWindow(ResultsStatsView("Test results stats"))

        # Model. Persistence:
        resultsDAO = ResultsDAO()
        resultsStatsDAO = ResultsStatsDAO()

        # Model. Business:
        textToSpeech = TextToSpeech('es', False)
        camera = WebcamImage()
        gazePredictor = GazePredictor()
        settings = Settings()
        latexManager = LaTeXManager()
        # naoImage = NAOImage()

        resultsManager = ResultsManager(resultsDAO, latexManager, settings)
        resultsStatsManager = ResultsStatsManager(resultsStatsDAO)

        calibrationManager = CalibrationManager(resultsManager, resultsStatsManager, camera, gazePredictor,
                                                textToSpeech, settings)
        testManager = TestManager(resultsManager, resultsStatsManager, camera, gazePredictor, textToSpeech, settings)

        # Controladors
        initController = InitController(navigationController, initView, settings)
        menuController = MenuController(navigationController, menuView)

        calibrationController = CalibrationController(navigationController, calibrationManager, calibrationView)
        testController = TestController(navigationController, testManager, testView)

        calibrationResultsController = CalibrationResultsController(navigationController, resultsManager,
                                                                    calibrationResultsView)
        testResultsController = TestResultsController(navigationController, resultsManager, testResultsView)

        calibrationResultsStatsController = CalibrationResultsStatsController(navigationController,
                                                                              calibrationResultsStatsView,
                                                                              resultsStatsManager)
        testResultsStatsController = TestResultsStatsController(navigationController, testResultsStatsView,
                                                                resultsStatsManager)

        settingsController = SettingsController(navigationController, settingsView, settings)

        navigationController.setControllers(initController, menuController, calibrationController,
                                            testController, calibrationResultsController,
                                            testResultsController, calibrationResultsStatsController,
                                            testResultsStatsController, settingsController)

        navigationController.showInitWindow()
        navigationController.exit()
    except:
        print(traceback.format_exc())


if __name__ == '__main__':
    main()
