"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsStatsDAO.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import csv
import os
import pandas as pd


class ResultsStatsDAO:
    EXPERIMENTAL_RESULTS_FOLDER_NAME = "Experimental results"
    CALIBRATION_SETTINGS_RECORDS_CSV_FILE_PATH = 'calibrationSettingsRecords.csv'
    TEST_SETTINGS_RECORDS_CSV_FILE_PATH = 'testSettingsRecords.csv'
    COLUMN_NAMES = ['Attempt ID', 'User name', 'Rounds No.', 'Points No.', 'Samples/point No.',
                    'Distance to screen (cm)', 'Screen', 'Camera', 'Prediction method']

    def __init__(self):
        self.calibrationSettingsRecordsCSVFilePath = os.path.join(self.EXPERIMENTAL_RESULTS_FOLDER_NAME,
                                                                  self.CALIBRATION_SETTINGS_RECORDS_CSV_FILE_PATH)
        self.testSettingsRecordsCSVFilePath = os.path.join(self.EXPERIMENTAL_RESULTS_FOLDER_NAME,
                                                           self.TEST_SETTINGS_RECORDS_CSV_FILE_PATH)

    def _addRowToCSVFile(self, row, csvFilePath, mode):
        if not os.path.exists(csvFilePath):
            directory = os.path.dirname(csvFilePath)
            os.makedirs(directory, exist_ok=True)

        with open(csvFilePath, mode) as file:
            writer = csv.writer(file)
            writer.writerow(row)

    def addNewCalibrationResultsStats(self, attemptID, settings):
        row = [attemptID, settings.userName, settings.numCalibrationRounds,
               settings.numCalibrationPoints, settings.numSamplesPerPoint,
               settings.distanceToScreen, settings.screen,
               settings.camera, settings.predictionMethod]

        if not os.path.exists(self.calibrationSettingsRecordsCSVFilePath):
            self._addRowToCSVFile(self.COLUMN_NAMES, self.calibrationSettingsRecordsCSVFilePath, 'w')

        self._addRowToCSVFile(row, self.calibrationSettingsRecordsCSVFilePath, 'a')

    def addNewTestResultsStats(self, attemptID, settings):
        row = [attemptID, settings.userName, settings.numTestRounds,
               settings.numTestPoints, settings.numSamplesPerPoint,
               settings.distanceToScreen, settings.screen,
               settings.camera, settings.predictionMethod]

        if not os.path.exists(self.testSettingsRecordsCSVFilePath):
            self._addRowToCSVFile(self.COLUMN_NAMES, self.testSettingsRecordsCSVFilePath, 'w')

        self._addRowToCSVFile(row, self.testSettingsRecordsCSVFilePath, 'a')

    def getCalibrationResultsStats(self):
        return pd.read_csv(self.calibrationSettingsRecordsCSVFilePath)

    def getTestResultsStats(self):
        return pd.read_csv(self.testSettingsRecordsCSVFilePath)
