"""-----------------------------------------------------------------------------------------------------------------------------------
CalibrationManager.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import traceback
import numpy as np
import cv2
import datetime
import time


class CalibrationManager:
    CALIBRATION_POINTS = [(-1, 1), (1, 0), (0, -1), (1, 1), (-1, 0), (0, 1), (1, -1), (-1, -1), (0, 0)]

    CALIBRATION_COLORS = [
        (1.0, 0.0, 0.0),  # Red
        (1.0, 0.5, 0.0),  # Orange
        (0.0, 1.0, 0.0),  # Green
        (0.0, 0.0, 1.0),  # Blue
        (0.5, 0.0, 0.5),  # Purple
        (1.0, 0.0, 1.0),  # Pink
        (0.0, 0.7, 0.9),  # Light Blue
        (0.6, 0.4, 0.2),  # Brown
        (0.0, 0.9, 0.6),  # Light Green
    ]

    POSITIONS = ['arriba a la izquierda', 'a la derecha', 'abajo', 'arriba a la derecha', 'a la izquierda', 'arriba', 'abajo a al derecha',
                 'abajo a la izquierda', 'al centro']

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

    def resetCalibration(self):
        self._initVars()

    def _initVars(self):
        self.currentCalibrationPoint = 0
        self.currentCalibrationRound = 0
        self.currentSampleNumber = 0
        self.movementIndex = 0
        self.positionIndex = 0

        self.calibrationMatrix = []

        self.calibrationMatrixWithBeta = []
        self.calibrationMatrixWithoutBeta = []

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

        # self.textToSpeech.play("Por favor, mire " + self.POSITIONS[0] + " " + self.MOVEMENTS[0] + ". Pulse 'Espacio' cuando esté listo.")
        print("Por favor, mire " + self.POSITIONS[0] + " " + self.MOVEMENTS[0] + ". Pulse 'Espacio' cuando esté listo.")

    def _writeFileHeaders(self):
        filePath = self.resultsManager.getFilePath(self.attemptID, "Calibration", "Results")
        self.resultsManager.addNewFile(filePath, "points.csv", ["alpha", "beta", "x", "y", "px", "py"])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "With beta",
                                                           "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_calibration_matrix_with_beta.csv",
                                       ["alpha", "beta", "x", "y"])
        self.resultsManager.addNewFile(filePath, "lambdas_vectors_with_beta.csv", ["lambdasPx", "lambdasPy"])
        self.resultsManager.addNewFile(filePath, "predictions_with_beta.csv", ["predictedPx", "predictedPy"])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "Without beta",
                                                           "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_calibration_matrix_without_beta.csv", ["alpha", "x", "y"])
        self.resultsManager.addNewFile(filePath, "lambdas_vectors_without_beta.csv", ["lambdasPx", "lambdasPy"])
        self.resultsManager.addNewFile(filePath, "predictions_without_beta.csv", ["predictedPx", "predictedPy"])

    def playInstructions(self):
        self.positionIndex += 1

        if self.positionIndex == len(self.POSITIONS):
            self.positionIndex = 0
            self.movementIndex += 1

            if self.movementIndex == len(self.MOVEMENTS):
                return

        # self.textToSpeech.reset()
        # self.textToSpeech.play("Mire " + self.POSITIONS[self.positionIndex] + " " + self.MOVEMENTS[self.movementIndex] + ". Pulse 'Espacio' cuando esté listo.")
        print("Mire " + self.POSITIONS[self.positionIndex] + " " + self.MOVEMENTS[self.movementIndex] + ". Pulse 'Espacio' cuando esté listo.")

    def processNewPoint(self):
        try:
            if self.currentCalibrationPoint < self.settings.numCalibrationPoints:
                if self._calibrationHasFinished():
                    self._processPoint()  # Process last point

                    print("Calibration finished")
                    self.calibrationMatrix = np.vstack(self.calibrationMatrix)  # Convert calibration matrix to numpy array

                    self._setCalibrationParametersVectors()

                    # [NORMALIZE CALIBRATION VECTORS]
                    self._normalizeAlphaVector()
                    self._normalizeBetaVector()
                    self._normalizeXVector()
                    self._normalizeYVector()

                    # Write file headers.
                    self._writeFileHeaders()

                    self._calculateMatrixEquationVectorsWithBeta()
                    self._calculatePredictionsResultsWithBeta()
                    self._saveDataInCSVFileWithBeta()

                    # Procedure without beta
                    self._calculateMatrixEquationVectorsWithoutBeta()
                    self._calculatePredictionsResultsWithoutBeta()
                    self._saveDataInCSVFileWithoutBeta()

                    # Generate the LaTeX tables
                    filePath = self.resultsManager.getFilePath(self.attemptID, "Calibration", "Results")
                    self.resultsManager.writeLaTeXTable(filePath, "calibration_with_beta.tex",
                                                        self.predictedPxMeanVectorWithBeta,
                                                        self.predictedPyMeanVectorWithBeta,
                                                        self.predictedPxStdVectorWithBeta,
                                                        self.predictedPyStdVectorWithBeta,
                                                        self.pxAbsVectorWithBeta, self.pyAbsVectorWithBeta)

                    self.resultsManager.writeLaTeXTable(filePath, "calibration_without_beta.tex",
                                                        self.predictedPxMeanVectorWithoutBeta,
                                                        self.predictedPyMeanVectorWithoutBeta,
                                                        self.predictedPxStdVectorWithoutBeta,
                                                        self.predictedPyStdVectorWithoutBeta,
                                                        self.pxAbsVectorWithoutBeta, self.pyAbsVectorWithoutBeta)

                    # Plot the results
                    self.resultsManager.plotResults("Calibration results with beta", filePath,
                                                    "calibration_results_with_beta",
                                                    self.predictedPxMeanVectorWithBeta,
                                                    self.predictedPyMeanVectorWithBeta,
                                                    self.predictedPxStdVectorWithBeta,
                                                    self.predictedPyStdVectorWithBeta,
                                                    self.settings.numCalibrationPoints, self.CALIBRATION_POINTS,
                                                    self.CALIBRATION_COLORS)

                    self.resultsManager.plotResults("Calibration results without beta", filePath,
                                                    "calibration_results_without_beta",
                                                    self.predictedPxMeanVectorWithoutBeta,
                                                    self.predictedPyMeanVectorWithoutBeta,
                                                    self.predictedPxStdVectorWithoutBeta,
                                                    self.predictedPyStdVectorWithoutBeta,
                                                    self.settings.numCalibrationPoints, self.CALIBRATION_POINTS,
                                                    self.CALIBRATION_COLORS)

                    # Save the results stats in the database
                    self.resultsStatsManager.addNewCalibrationResultsStats(self.attemptID, self.settings)

                else:
                    self._processPoint()
                    self.currentCalibrationPoint += 1
            else:
                self.currentCalibrationRound += 1

                if self.currentCalibrationRound < self.settings.numCalibrationRounds:
                    self.currentCalibrationPoint = 0
                    self._processPoint()
                    self.currentCalibrationPoint += 1
        except:
            traceback.print_exc()

    def _processPoint(self):
        print("Processing point ", self.currentCalibrationPoint)

        self.playInstructions()

        self.currentSampleNumber = 0

        while self.currentSampleNumber < self.settings.numSamplesPerPoint:
            self._writeNewCalibrationPoint()
            self.currentSampleNumber += 1
            time.sleep(0.125)

    def _calibrationHasFinished(self):
        if self.currentCalibrationPoint == (self.settings.numCalibrationPoints - 1):
            if self.currentCalibrationRound == (self.settings.numCalibrationRounds - 1):
                return True

        return False

    def _writeNewCalibrationPoint(self):
        px, py = self.CALIBRATION_POINTS[self.currentCalibrationPoint]

        frame = self.camera.getFrame()
        self._saveCalibrationFrame(frame, "Raw frames")

        alpha, beta = self.gazePredictor.getEyesParametersFromFrame(frame)
        x, y = self.gazePredictor.getHeadParametersFromFrame(frame)

        frame = self.gazePredictor.drawFaceMesh(frame)
        self._editCalibrationFrame(frame, alpha, beta, x, y, px, py)
        self._saveCalibrationFrame(frame, "Processed frames")

        self.calibrationMatrix.append(np.array([alpha, beta, x, y, px, py]))

        filePath = self.resultsManager.getFilePath(self.attemptID, "Calibration", "Results")
        self.resultsManager.addNewFile(filePath, f"points.csv", [alpha, beta, x, y, px, py])

    def _calculateMatrixEquationVectorsWithBeta(self):
        self.calibrationMatrixWithBeta = np.array([self.alphaVector, self.betaVector, self.xVector, self.yVector]).T
        self.GramMatrixWithBeta = self._calculateGramMatrix(
            np.array([self.alphaVector, self.betaVector, self.xVector, self.yVector]))
        self.pxDotProductsVectorWithBeta = self._calculateDotProductsVector(
            np.array([self.alphaVector, self.betaVector, self.xVector, self.yVector]), self.pxVector)
        self.pyDotProductsVectorWithBeta = self._calculateDotProductsVector(
            np.array([self.alphaVector, self.betaVector, self.xVector, self.yVector]), self.pyVector)
        self.pxLambdasVectorWithBeta = self._calculateLambdas(self.GramMatrixWithBeta, self.pxDotProductsVectorWithBeta)
        self.pyLambdasVectorWithBeta = self._calculateLambdas(self.GramMatrixWithBeta, self.pyDotProductsVectorWithBeta)

        self.resultsManager.resultsDAO.pxLambdasVectorWithBeta = self.pxLambdasVectorWithBeta
        self.resultsManager.resultsDAO.pyLambdasVectorWithBeta = self.pyLambdasVectorWithBeta

    def _calculateMatrixEquationVectorsWithoutBeta(self):
        self.calibrationMatrixWithoutBeta = np.array([self.alphaVector, self.xVector, self.yVector]).T
        self.GramMatrixWithoutBeta = self._calculateGramMatrix(np.array([self.alphaVector, self.xVector, self.yVector]))
        self.pxDotProductsVectorWithoutBeta = self._calculateDotProductsVector(
            np.array([self.alphaVector, self.xVector, self.yVector]), self.pxVector)
        self.pyDotProductsVectorWithoutBeta = self._calculateDotProductsVector(
            np.array([self.alphaVector, self.xVector, self.yVector]), self.pyVector)
        self.pxLambdasVectorWithoutBeta = self._calculateLambdas(self.GramMatrixWithoutBeta,
                                                                 self.pxDotProductsVectorWithoutBeta)
        self.pyLambdasVectorWithoutBeta = self._calculateLambdas(self.GramMatrixWithoutBeta,
                                                                 self.pyDotProductsVectorWithoutBeta)

        self.resultsManager.resultsDAO.pxLambdasVectorWithoutBeta = self.pxLambdasVectorWithoutBeta
        self.resultsManager.resultsDAO.pyLambdasVectorWithoutBeta = self.pyLambdasVectorWithoutBeta

    def _setCalibrationParametersVectors(self):
        self.alphaVector = self.calibrationMatrix[:, 0]
        self.betaVector = self.calibrationMatrix[:, 1]
        self.xVector = self.calibrationMatrix[:, 2]
        self.yVector = self.calibrationMatrix[:, 3]
        self.pxVector = self.calibrationMatrix[:, 4]
        self.pyVector = self.calibrationMatrix[:, 5]

    def _calculateGramMatrix(self, calibrationParametersArray):
        GramMatrix = []

        for i in range(0, len(calibrationParametersArray)):
            row = []

            for j in range(0, len(calibrationParametersArray)):
                row.append(np.dot(calibrationParametersArray[i], calibrationParametersArray[j]))

            GramMatrix.append(row)

        return np.vstack(GramMatrix)

    def _calculateDotProductsVector(self, calibrationParametersArray, pVector):
        dotProductsVector = []

        for i in range(0, len(calibrationParametersArray)):
            dotProductsVector.append(np.dot(calibrationParametersArray[i], pVector))

        return np.vstack(dotProductsVector)

    def _calculateLambdas(self, gramMatrix, dotProductsVector):
        return np.array(np.linalg.inv(gramMatrix) @ dotProductsVector).flatten()

    def _calculatePredictionsResultsWithBeta(self):
        # CALCULATE PREDICTED VECTORS PX AND PY [ARRAYS OF (NUM_ROUNDS * NUM_SAMPLES_PER_POINT * NUM_POINTS) ELEMENTS]:
        self.predictedPxVectorWithBeta = np.dot(self.calibrationMatrixWithBeta, self.pxLambdasVectorWithBeta)
        self.predictedPyVectorWithBeta = np.dot(self.calibrationMatrixWithBeta, self.pyLambdasVectorWithBeta)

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
        self.predictedPxVectorWithoutBeta = np.dot(self.calibrationMatrixWithoutBeta, self.pxLambdasVectorWithoutBeta)
        self.predictedPyVectorWithoutBeta = np.dot(self.calibrationMatrixWithoutBeta, self.pyLambdasVectorWithoutBeta)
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

        for p in range(self.settings.numCalibrationPoints):
            compressedPredictedVector = []

            for r in range(self.settings.numCalibrationRounds):
                for s in range(self.settings.numSamplesPerPoint):
                    sample = predictedVector[
                        (r * self.settings.numCalibrationPoints * self.settings.numSamplesPerPoint) + (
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
            absVector.append(abs(predictedMeanVector[i] - self.CALIBRATION_POINTS[i][id]))

        absVector = np.vstack(absVector).flatten()

        return absVector

    def _normalizeAlphaVector(self):
        self.resultsManager.resultsDAO.minAlpha = np.min(self.alphaVector)
        self.resultsManager.resultsDAO.maxAlpha = np.max(self.alphaVector)
        self.resultsManager.resultsDAO.avgAlpha = (self.resultsManager.resultsDAO.minAlpha + self.resultsManager.resultsDAO.maxAlpha) / 2.0

        # Loop to normalize alpha.
        for i in range(len(self.alphaVector)):
            self.alphaVector[i] = (self.alphaVector[i] - self.resultsManager.resultsDAO.avgAlpha) / (
                        self.resultsManager.resultsDAO.maxAlpha - self.resultsManager.resultsDAO.minAlpha)

    def _normalizeBetaVector(self):
        self.resultsManager.resultsDAO.minBeta = np.min(self.betaVector)
        self.resultsManager.resultsDAO.maxBeta = np.max(self.betaVector)
        self.resultsManager.resultsDAO.avgBeta = (self.resultsManager.resultsDAO.minBeta + self.resultsManager.resultsDAO.maxBeta) / 2.0

        # Loop to normalize beta.
        for i in range(len(self.betaVector)):
            self.betaVector[i] = (self.betaVector[i] - self.resultsManager.resultsDAO.avgBeta) / (self.resultsManager.resultsDAO.maxBeta - self.resultsManager.resultsDAO.minBeta)

    def _normalizeXVector(self):
        self.resultsManager.resultsDAO.minX = np.min(self.xVector)
        self.resultsManager.resultsDAO.maxX = np.max(self.xVector)
        self.resultsManager.resultsDAO.avgX = (self.resultsManager.resultsDAO.minX + self.resultsManager.resultsDAO.maxX) / 2.0

        # Loop to normalize x.
        for i in range(len(self.xVector)):
            self.xVector[i] = (self.xVector[i] - self.resultsManager.resultsDAO.avgX) / (self.resultsManager.resultsDAO.maxX - self.resultsManager.resultsDAO.minX)

    def _normalizeYVector(self):
        self.resultsManager.resultsDAO.minY = np.min(self.yVector)
        self.resultsManager.resultsDAO.maxY = np.max(self.yVector)
        self.resultsManager.resultsDAO.avgY = (self.resultsManager.resultsDAO.minY + self.resultsManager.resultsDAO.maxY) / 2.0

        # Loop to normalize y.
        for i in range(len(self.yVector)):
            self.yVector[i] = (self.yVector[i] - self.resultsManager.resultsDAO.avgY) / (self.resultsManager.resultsDAO.maxY - self.resultsManager.resultsDAO.minY)

    def _saveDataInCSVFileWithBeta(self):
        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "With beta",
                                                           "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_calibration_matrix_with_beta.csv",
                                       self.calibrationMatrixWithBeta)
        self.resultsManager.addNewFile(filePath, "gram_matrix_with_beta.csv", self.GramMatrixWithBeta)
        self.resultsManager.addNewFile(filePath, "lambdas_vectors_with_beta.csv",
                                       [self.pxLambdasVectorWithBeta, self.pyLambdasVectorWithBeta])
        self.resultsManager.addNewFile(filePath, "predictions_with_beta.csv",
                                       [self.predictedPxVectorWithBeta, self.predictedPyVectorWithBeta])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "With beta", "Results")
        self.resultsManager.addNewFile(filePath, 'predicted_px_mean_vector_with_beta.csv', self.predictedPxMeanVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_mean_vector_with_beta.csv', self.predictedPyMeanVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_std_vector_with_beta.csv', self.predictedPxStdVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_std_vector_with_beta.csv', self.predictedPyStdVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_abs_vector_with_beta.csv', self.pxAbsVectorWithBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_abs_vector_with_beta.csv', self.pyAbsVectorWithBeta)

    def _saveDataInCSVFileWithoutBeta(self):
        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "Without beta",
                                                           "Calculated vectors")
        self.resultsManager.addNewFile(filePath, "normalized_calibration_matrix_without_beta.csv",
                                       self.calibrationMatrixWithoutBeta)
        self.resultsManager.addNewFile(filePath, "gram_matrix_without_beta.csv", self.GramMatrixWithoutBeta)
        self.resultsManager.addNewFile(filePath, "lambdas_vectors_without_beta.csv",
                                       [self.pxLambdasVectorWithoutBeta, self.pyLambdasVectorWithoutBeta])
        self.resultsManager.addNewFile(filePath, "predictions_without_beta.csv",
                                       [self.predictedPxVectorWithoutBeta, self.predictedPyVectorWithoutBeta])

        filePath = self.resultsManager.getExtendedFilePath(self.attemptID, "Calibration", "Without beta", "Results")
        self.resultsManager.addNewFile(filePath, 'predicted_px_mean_vector_without_beta.csv', self.predictedPxMeanVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_mean_vector_without_beta.csv', self.predictedPyMeanVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_std_vector_without_beta.csv', self.predictedPxStdVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_std_vector_without_beta.csv', self.predictedPyStdVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_px_abs_vector_without_beta.csv', self.pxAbsVectorWithoutBeta)
        self.resultsManager.addNewFile(filePath, 'predicted_py_abs_vector_without_beta.csv', self.pyAbsVectorWithoutBeta)

    def _editCalibrationFrame(self, frame, alpha, beta, x, y, px, py):
        cv2.putText(frame, "a = " + str(round(alpha, 3)), (25, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "b = " + str(round(beta, 3)), (25, 100), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "x =  " + str(round(x, 3)), (25, 150), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "y = " + str(round(y, 3)), (25, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "px = " + str(px), (25, 250), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)
        cv2.putText(frame, "py = " + str(py), (25, 300), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 2)

    def _saveCalibrationFrame(self, frame, type):
        filePath = self.resultsManager.getFilePath(self.attemptID, "Calibration", type)
        fileName = f"R_{self.currentCalibrationRound}_P_{self.currentCalibrationPoint}_S_{self.currentSampleNumber}.jpg"
        self.resultsManager.saveNewFrame(filePath, fileName, frame)
