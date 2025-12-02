"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsManager.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import os
from matplotlib import pyplot as plt

'''+++++++++++++
Project imports
+++++++++++++'''
from Model.business.PredictionsPlotter import PredictionsPlotter


class ResultsManager:
    def __init__(self, resultsDAO, latexManager, settings):
        self.resultsDAO = resultsDAO
        self.latexManager = latexManager
        self.settings = settings

    def getFilePath(self, attemptID, calibrationFlag, folderName):
        return self.resultsDAO.getFilePath(self.settings.userName, attemptID, calibrationFlag, folderName)

    def getExtendedFilePath(self, attemptID, calibrationFlag, withBetaFlag, folderName):
        return self.resultsDAO.getExtendedFilePath(self.settings.userName, attemptID, calibrationFlag, withBetaFlag, folderName)

    def addNewFile(self, filePath, fileName, data):
        self.resultsDAO.addNewFile(filePath, fileName, data)

    def writeLaTeXTable(self, filePath, fileName, predicted_px, predicted_py, px_std, py_std, px_abs, py_abs):
        self.latexManager.writeLaTeXTable(filePath, fileName, predicted_px, predicted_py, px_std, py_std, px_abs,
                                          py_abs)

    def plotResults(self, windowTitle, filePath, fileName, predicted_px_mean, predicted_py_mean, px_std, py_std,
                    numPoints, points, colors):
        predictionsPlotter = PredictionsPlotter()
        predictionsPlotter.setPlotTitle(windowTitle)

        for i in range(0, numPoints):
            point = (predicted_px_mean[i], predicted_py_mean[i])

            predictionsPlotter.plotEllipse(point, px_std[i], py_std[i], colors[i])
            predictionsPlotter.drawVector(points[i], point, colors[i], f"Point {i + 1}")

        # Show the legend outside the plot
        plt.legend(loc='upper left', bbox_to_anchor=(1, 1))

        # Show the plot
        plt.axhline(0, color='black', linewidth=0.5)
        plt.axvline(0, color='black', linewidth=0.5)

        # plt.show()

        plt.savefig(os.path.join(filePath, fileName) + '.png', dpi=700, bbox_inches='tight')
        plt.savefig(os.path.join(filePath, fileName) + '.pgf', dpi=700, bbox_inches='tight')

    def saveNewFrame(self, filepath, fileName, frame):
        self.resultsDAO.saveNewFrame(filepath, fileName, frame)
