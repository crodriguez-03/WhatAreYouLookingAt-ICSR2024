"""-----------------------------------------------------------------------------------------------------------------------------------
TestManager.py
-----------------------------------------------------------------------------------------------------------------------------------"""

# Per fer els càlculs i estimacions, aquesta classe agafa els resultats de l'última calibració següents:
'''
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
'''

'''+++++++++++++
External imports
+++++++++++++'''
import numpy as np
import cv2
import datetime
import time
import traceback

class TestManager:
    TEST_POINTS = [(-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5), (-1, 1), (1, 1), (1, -1), (-1, -1)]

    TEST_COLORS = [
        (1.0, 0.0, 0.0),  # Red
        (1.0, 0.5, 0.0),  # Orange
        (0.0, 1.0, 0.0),  # Green
        (0.0, 0.0, 1.0),  # Blue
        (0.5, 0.0, 0.5),  # Purple
        (1.0, 0.0, 1.0),  # Pink
        (0.0, 0.7, 0.9),  # Light Blue
        (0.6, 0.4, 0.2),  # Brown
    ]

    POSITIONS = ['arriba al centro-izquierdo', 'arriba al centro-derecho', 'abajo al centro-derecho', 'abajo al centro-izquierdo',
                 'arriba a la izquierda', 'arriba a la derecha', 'abajo a la derecha', 'abajo a la izquierda']
    MOVEMENTS = ['moviendo su cabeza', 'moviendo su cabeza', 'moviendo los ojos sin mover la cabeza',
                 'moviendo los ojos sin mover la cabeza']

    def __init__(self, resultsManager, resultsStatsManager, camera, gazePredictor, textToSpeech, settings):
        self.attemptID = None
        self.resultsManager = resultsManager
        self.resultsStatsManager = resultsStatsManager
        self.camera = camera
        self.gazePredictor = gazePredictor
        self.textToSpeech = textToSpeech
        self.settings = settings

        self._initVars()

    def resetTest(self):
        self._initVars()

    def _initVars(self):
        self.currentTestPoint = 0
        self.currentTestRound = 0
        self.currentSampleNumber = 0
        self.movementIndex = 0
        self.positionIndex = 0

        self.testMatrix = []

        self.testMatrixWithBeta = []
        self.testMatrixWithoutBeta = []

        self.alphaVector = []
        self.betaVector = []
        self.xVector = []
        self.yVector = []
        self.pxVector = []
        self.pyVector = []

        self.GramMatrixWithBeta = []
        self.GramMatrixWithoutBeta = []

        self.pxDotProductsVectorWithBeta = []
        self.pxDotProductsVectorWithoutBeta = []

        self.pyDotProductsVectorWithBeta = []
        self.pyDotProductsVectorWithoutBeta = []

        self.pxLambdasVectorWithBeta = []
        self.pxLambdasVectorWithoutBeta = []

        self.pyLambdasVectorWithBeta = []
        self.pyLambdasVectorWithoutBeta = []

        self.predictedPxVectorWithBeta = []
        self.predictedPxVectorWithoutBeta = []

        self.predictedPyVectorWithBeta = []
        self.predictedPyVectorWithoutBeta = []

        self.predictedPxMatrixWithBeta = []
        self.predictedPxMatrixWithoutBeta = []

        self.predictedPyMatrixWithBeta = []
        self.predictedPyMatrixWithoutBeta = []

        self.predictedPxMeanVectorWithBeta = []
        self.predictedPxMeanVectorWithoutBeta = []

        self.predictedPyMeanVectorWithBeta = []
        self.predictedPyMeanVectorWithoutBeta = []

        self.predictedPxStdVectorWithBeta = []
        self.predictedPxStdVectorWithoutBeta = []

        self.predictedPyStdVectorWithBeta = []
        self.predictedPyStdVectorWithoutBeta = []

        self.pxAbsVectorWithBeta = []
        self.pxAbsVectorWithoutBeta = []

        self.pyAbsVectorWithBeta = []
        self.pyAbsVectorWithoutBeta = []

    def setAttemptID(self):
        self.attemptID = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        # self.textToSpeech.play("Por favor, mire " + self.POSITION[0] + " " + self.MOVEMENT[0] + ". Pulse 'Espacio' cuando esté listo.")
        print("Por favor, mire " + self.POSITIONS[0] + " " + self.MOVEMENTS[0] + ". Pulse 'Espacio' cuando esté listo.")

    def _writeFileHeaders(self):
        filePath = self.resultsManager.getFilePath(self.attemptID, "Test", "Results")
        self.resultsManager.addNewFile(filePath, "points.csv", ["alpha", "beta", "x", "y", "px", "py"])
        self.resultsManager.addNewFile(filePath, "normalized_points.csv", ["alpha", "beta", "x", "y", "px", "py"])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "With beta", "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_test_matrix_with_beta.csv", ["alpha", "beta", "x", "y"])
        self.resultsManager.addNewFile(filePath, "predictions_with_beta.csv", ["predictedPx", "predictedPy"])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "Without beta", "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_test_matrix_without_beta.csv", ["alpha", "x", "y"])
        self.resultsManager.addNewFile(filePath, "predictions_without_beta.csv", ["predictedPx", "predictedPy"])

    def playInstructions(self):
        self.positionIndex += 1

        if self.positionIndex == len(self.POSITIONS):
            self.positionIndex = 0
            self.movementIndex += 1

            if self.movementIndex == len(self.MOVEMENTS):
                return

        # self.textToSpeech.reset()
        # self.textToSpeech.play("Mire " + self.POSITIONS[self.positionIndex] + " " +  self.MOVEMENTS[self.movementIndex] + ". Pulse 'Espacio' cuando esté listo.")
        print("Mire " + self.POSITIONS[self.positionIndex] + " " + self.MOVEMENTS[self.movementIndex] + ". Pulse 'Espacio' cuando esté listo.")

    def processNewPoint(self):
        try:
            if self.currentTestPoint < self.settings.numTestPoints:
                if self._testHasFinished():
                    self._processPoint()  # Process last point

                    print("Test finished")
                    self.testMatrix = np.vstack(self.testMatrix)  # Convert test matrix to numpy array

                    try:
                        # Write file headers.
                        self._writeFileHeaders()

                        self.testMatrixWithBeta = np.array([self.testMatrix[:, 0],
                                                            self.testMatrix[:, 1],
                                                            self.testMatrix[:, 2],
                                                            self.testMatrix[:, 3]]).T

                        self._calculatePredictionsResultsWithBeta()
                        self._saveDataInCSVFileWithBeta()

                        # Procedure without beta
                        self.testMatrixWithoutBeta = np.array([self.testMatrix[:, 0],
                                                               self.testMatrix[:, 2],
                                                               self.testMatrix[:, 3]]).T

                        self._calculatePredictionsResultsWithoutBeta()
                        self._saveDataInCSVFileWithoutBeta()

                        print("Test calculations completed successfully!")

                        filePath = self.resultsManager.getFilePath(self.attemptID, "Test", "Results")

                        # TODO: Generate the LaTeX tables --> vigilar perquè la taula és diferent a la de la calibració i, per tant, peta l'error: 'All arrays must be of the same length'
                        '''
                        self.resultsManager.writeLaTeXTable(filePath, "test_with_beta.tex",
                                                            self.predictedPxMeanVectorWithBeta,
                                                            self.predictedPyMeanVectorWithBeta,
                                                            self.predictedPxStdVectorWithBeta,
                                                            self.predictedPyStdVectorWithBeta,
                                                            self.pxAbsVectorWithBeta, self.pyAbsVectorWithBeta)

                        self.resultsManager.writeLaTeXTable(filePath, "test_without_beta.tex",
                                                            self.predictedPxMeanVectorWithoutBeta,
                                                            self.predictedPyMeanVectorWithoutBeta,
                                                            self.predictedPxStdVectorWithoutBeta,
                                                            self.predictedPyStdVectorWithoutBeta,
                                                            self.pxAbsVectorWithoutBeta, self.pyAbsVectorWithoutBeta)
                        
                        '''

                        # Plot the results
                        self.resultsManager.plotResults("Test results with beta", filePath, "test_results_with_beta",
                                                        self.predictedPxMeanVectorWithBeta,
                                                        self.predictedPyMeanVectorWithBeta,
                                                        self.predictedPxStdVectorWithBeta,
                                                        self.predictedPyStdVectorWithBeta,
                                                        self.settings.numTestPoints, self.TEST_POINTS, self.TEST_COLORS)

                        self.resultsManager.plotResults("Test results without beta", filePath, "test_results_without_beta",
                                                        self.predictedPxMeanVectorWithoutBeta,
                                                        self.predictedPyMeanVectorWithoutBeta,
                                                        self.predictedPxStdVectorWithoutBeta,
                                                        self.predictedPyStdVectorWithoutBeta,
                                                        self.settings.numTestPoints, self.TEST_POINTS, self.TEST_COLORS)

                        # Save the results stats in the database
                        self.resultsStatsManager.addNewTestResultsStats(self.attemptID, self.settings)

                    except Exception as e:
                        print(str(e))
                        traceback.print_exc()

                else:
                    self._processPoint()
                    self.currentTestPoint += 1
            else:
                self.currentTestRound += 1

                if self.currentTestRound < self.settings.numTestRounds:
                    self.currentTestPoint = 0
                    self._processPoint()
                    self.currentTestPoint += 1
        except:
            traceback.print_exc()

    def _processPoint(self):
        print("Processing point ", self.currentTestPoint)

        self.playInstructions()

        self.currentSampleNumber = 0

        while self.currentSampleNumber < self.settings.numSamplesPerPoint:
            self._writeNewTestPoint()
            self.currentSampleNumber += 1
            time.sleep(0.125)

    def _testHasFinished(self):
        if self.currentTestPoint == (self.settings.numTestPoints - 1):
            if self.currentTestRound == (self.settings.numTestRounds - 1):
                return True

        return False

    def _writeNewTestPoint(self):
        px, py = self.TEST_POINTS[self.currentTestPoint]

        frame = self.camera.getFrame()

        alpha, beta = self.gazePredictor.getEyesParametersFromFrame(frame)
        x, y = self.gazePredictor.getHeadParametersFromFrame(frame)

        self._editTestFrame(frame, alpha, beta, x, y, px, py)
        self._saveTestFrame(frame)

        filePath = self.resultsManager.getFilePath(self.attemptID, "Test", "Results")
        self.resultsManager.addNewFile(filePath, f"points.csv", [alpha, beta, x, y, px, py])

        # Normalize alpha, beta, x and y.
        alpha = (alpha - self.resultsManager.resultsDAO.avgAlpha) / (self.resultsManager.resultsDAO.maxAlpha - self.resultsManager.resultsDAO.minAlpha)
        beta = (beta - self.resultsManager.resultsDAO.avgBeta) / (self.resultsManager.resultsDAO.maxBeta - self.resultsManager.resultsDAO.minBeta)
        x = (x - self.resultsManager.resultsDAO.avgX) / (self.resultsManager.resultsDAO.maxX - self.resultsManager.resultsDAO.minX)
        y = (y - self.resultsManager.resultsDAO.avgY) / (self.resultsManager.resultsDAO.maxY - self.resultsManager.resultsDAO.minY)

        self.testMatrix.append(np.array([alpha, beta, x, y, px, py]))

        filePath = self.resultsManager.getFilePath(self.attemptID, "Test", "Results")
        self.resultsManager.addNewFile(filePath, f"normalized_points.csv", [alpha, beta, x, y, px, py])


    def _calculatePredictionsResultsWithBeta(self):
        # CALCULATE PREDICTED VECTORS PX AND PY [ARRAYS OF (NUM_ROUNDS * NUM_SAMPLES_PER_POINT * NUM_POINTS) ELEMENTS]:
        self.predictedPxVectorWithBeta = np.dot(self.testMatrixWithBeta,
                                                self.resultsManager.resultsDAO.pxLambdasVectorWithBeta)
        self.predictedPyVectorWithBeta = np.dot(self.testMatrixWithBeta,
                                                self.resultsManager.resultsDAO.pyLambdasVectorWithBeta)

        # COMPRESS THE VECTORS PX AND PY INTO A MATRIX OF (NUM_POINTS x NUM_SAMPLES) PER POINT COLUMNS
        self.predictedPxMatrixWithBeta = self._compressedPredictedMatrix(self.predictedPxVectorWithBeta)
        self.predictedPyMatrixWithBeta = self._compressedPredictedMatrix(self.predictedPyVectorWithBeta)

        # CALCULATE PREDICTED PX AND PY MEAN
        self.predictedPxMeanVectorWithBeta = self._calculatePredictedMeanVector(self.predictedPxMatrixWithBeta)
        self.predictedPyMeanVectorWithBeta = self._calculatePredictedMeanVector(self.predictedPyMatrixWithBeta)

        # CALCULATE PREDICTED PX AND PY STD
        self.predictedPxStdVectorWithBeta = self._calculatePredictedStdVector(self.predictedPxMatrixWithBeta)
        self.predictedPyStdVectorWithBeta = self._calculatePredictedStdVector(self.predictedPyMatrixWithBeta)

        # CALCULATE PX ABS AND PY ABS
        self.pxAbsVectorWithBeta = self._calculateAbsVector(self.predictedPxMeanVectorWithBeta, 0)
        self.pyAbsVectorWithBeta = self._calculateAbsVector(self.predictedPyMeanVectorWithBeta, 1)

    def _calculatePredictionsResultsWithoutBeta(self):
        self.predictedPxVectorWithoutBeta = np.dot(self.testMatrixWithoutBeta,
                                                   self.resultsManager.resultsDAO.pxLambdasVectorWithoutBeta)
        self.predictedPyVectorWithoutBeta = np.dot(self.testMatrixWithoutBeta,
                                                   self.resultsManager.resultsDAO.pyLambdasVectorWithoutBeta)
        self.predictedPxMatrixWithoutBeta = self._compressedPredictedMatrix(self.predictedPxVectorWithoutBeta)
        self.predictedPyMatrixWithoutBeta = self._compressedPredictedMatrix(self.predictedPyVectorWithoutBeta)
        self.predictedPxMeanVectorWithoutBeta = self._calculatePredictedMeanVector(self.predictedPxMatrixWithoutBeta)
        self.predictedPyMeanVectorWithoutBeta = self._calculatePredictedMeanVector(self.predictedPyMatrixWithoutBeta)
        self.predictedPxStdVectorWithoutBeta = self._calculatePredictedStdVector(self.predictedPxMatrixWithoutBeta)
        self.predictedPyStdVectorWithoutBeta = self._calculatePredictedStdVector(self.predictedPyMatrixWithoutBeta)
        self.pxAbsVectorWithoutBeta = self._calculateAbsVector(self.predictedPxMeanVectorWithoutBeta, 0)
        self.pyAbsVectorWithoutBeta = self._calculateAbsVector(self.predictedPyMeanVectorWithoutBeta, 1)

    def _compressedPredictedMatrix(self, predictedVector):
        compressedPredictedMatrix = []

        for p in range(self.settings.numTestPoints):
            compressedPredictedVector = []

            for r in range(self.settings.numTestRounds):
                for s in range(self.settings.numSamplesPerPoint):
                    sample = predictedVector[
                        (r * self.settings.numTestPoints * self.settings.numSamplesPerPoint) + (
                                p * self.settings.numSamplesPerPoint) + s]
                    compressedPredictedVector.append(sample)

            compressedPredictedMatrix.append(compressedPredictedVector)

        compressedPredictedMatrix = np.vstack(compressedPredictedMatrix)

        return compressedPredictedMatrix

    def _calculatePredictedMeanVector(self, predictedMatrix):
        predictedMeanVector = []

        for i in range(0, len(predictedMatrix)):
            predictedMeanVector.append(np.mean(predictedMatrix[i]))

        predictedMeanVector = np.vstack(predictedMeanVector).flatten()

        return predictedMeanVector

    def _calculatePredictedStdVector(self, predictedMatrix):
        predictedStdVector = []

        for i in range(0, len(predictedMatrix)):
            predictedStdVector.append(np.std(predictedMatrix[i]))

        predictedStdVector = np.vstack(predictedStdVector).flatten()

        return predictedStdVector

    def _calculateAbsVector(self, predictedMeanVector, id):
        absVector = []

        for i in range(0, len(predictedMeanVector)):
            absVector.append(abs(predictedMeanVector[i] - self.TEST_POINTS[i][id]))

        absVector = np.vstack(absVector).flatten()

        return absVector

    def _saveDataInCSVFileWithBeta(self):
        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "With beta", "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_test_matrix_with_beta.csv", self.testMatrixWithBeta)
        self.resultsManager.addNewFile(filePath, "predictions_with_beta.csv", [self.predictedPxVectorWithBeta, self.predictedPyVectorWithBeta])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "With beta", "Results")
        self.resultsManager.addNewFile(filePath, 'predicted_px_mean_vector_with_beta.csv',
                                       self.predictedPxMeanVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_mean_vector_with_beta.csv',
                                       self.predictedPyMeanVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_std_vector_with_beta.csv',
                                       self.predictedPxStdVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_std_vector_with_beta.csv', self.predictedPyStdVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_abs_vector_with_beta.csv', self.pxAbsVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_abs_vector_with_beta.csv', self.pyAbsVectorWithBeta)

    def _saveDataInCSVFileWithoutBeta(self):
        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "Without beta", "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_test_matrix_without_beta.csv", self.testMatrixWithoutBeta)
        self.resultsManager.addNewFile(filePath, "predictions_without_beta.csv", [self.predictedPxVectorWithoutBeta, self.predictedPyVectorWithoutBeta])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Test", "Without beta", "Results")
        self.resultsManager.addNewFile(filePath, 'predicted_px_mean_vector_without_beta.csv',
                                       self.predictedPxMeanVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_mean_vector_without_beta.csv',
                                       self.predictedPyMeanVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_std_vector_without_beta.csv',
                                       self.predictedPxStdVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_std_vector_without_beta.csv',
                                       self.predictedPyStdVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_abs_vector_without_beta.csv',
                                       self.pxAbsVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_abs_vector_without_beta.csv',
                                       self.pyAbsVectorWithoutBeta)

    def _editTestFrame(self, frame, alpha, beta, x, y, px, py):
        cv2.putText(frame, "a = " + str(round(alpha, 3)), (25, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "b = " + str(round(beta, 3)), (25, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "x =  " + str(round(x, 3)), (25, 150), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "y = " + str(round(y, 3)), (25, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "px = " + str(px), (25, 250), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "py = " + str(py), (25, 300), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)

    def _saveTestFrame(self, frame):
        filePath = self.resultsManager.getFilePath(self.attemptID, "Test", "Frames")
        fileName = f"R_{self.currentTestRound}_P_{self.currentTestPoint}_S_{self.currentSampleNumber}.jpg"
        self.resultsManager.saveNewFrame(filePath, fileName, frame)
