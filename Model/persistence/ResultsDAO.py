"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsDAO.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import os
import csv
import cv2


class ResultsDAO:
    EXPERIMENTAL_RESULTS_FOLDER_NAME = "Experimental results"
    USER_RESULTS_FOLDER_NAME = "User results"

    def __init__(self):
        self.minAlpha = 0
        self.maxAlpha = 0
        self.avgAlpha = 0

        self.minBeta = 0
        self.maxBeta = 0
        self.avgBeta = 0

        self.minX = 0
        self.maxX = 0
        self.avgX = 0

        self.minY = 0
        self.maxY = 0
        self.avgY = 0

        self.pxLambdasVectorWithBeta = 0
        self.pyLambdasVectorWithBeta = 0

        self.pxLambdasVectorWithoutBeta = 0
        self.pyLambdasVectorWithoutBeta = 0

    def getFilePath(self, userName, attemptID, calibrationFlag, folderName):
        filePath = os.path.join(self.EXPERIMENTAL_RESULTS_FOLDER_NAME, self.USER_RESULTS_FOLDER_NAME)
        filePath = os.path.join(filePath, userName)
        filePath = os.path.join(filePath, calibrationFlag)
        filePath = os.path.join(filePath, attemptID)
        filePath = os.path.join(filePath, folderName)
        return filePath

    def getExtendedFilePath(self, userName, attemptID, calibrationFlag, withBetaFlag, folderName):
        filePath = os.path.join(self.EXPERIMENTAL_RESULTS_FOLDER_NAME, self.USER_RESULTS_FOLDER_NAME)
        filePath = os.path.join(filePath, userName)
        filePath = os.path.join(filePath, calibrationFlag)
        filePath = os.path.join(filePath, attemptID)
        filePath = os.path.join(filePath, withBetaFlag)
        filePath = os.path.join(filePath, folderName)
        return filePath

    def addNewFile(self, filePath, fileName, data):
        os.makedirs(filePath, exist_ok=True)

        filePath = os.path.join(filePath, fileName)

        self._addRowToCSVFile(data, filePath, 'a')

    def _addRowToCSVFile(self, row, csvFilePath, mode):
        if not os.path.exists(csvFilePath):
            directory = os.path.dirname(csvFilePath)
            os.makedirs(directory, exist_ok=True)

        with open(csvFilePath, mode) as file:
            writer = csv.writer(file)
            writer.writerow(row)

    def saveNewFrame(self, filePath, fileName, frame):
        os.makedirs(filePath, exist_ok=True)
        filePath = os.path.join(filePath, fileName)
        cv2.imwrite(filePath, frame)
