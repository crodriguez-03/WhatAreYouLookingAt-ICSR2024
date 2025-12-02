import math
import os
import numpy as np
from matplotlib import pyplot as plt

from Model.business.LaTeXManager import LaTeXManager
from Model.business.PredictionsPlotter import PredictionsPlotter
from Model.persistence.ResultsDAO import ResultsDAO

CALIBRATION_POINTS = [(-1, 1), (1, 0), (0, -1), (1, 1), (-1, 0), (0, 1), (1, -1), (-1, -1), (0, 0)]
NUM_CALIBRATION_PONTS = len(CALIBRATION_POINTS)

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

TEST_POINTS = [(-0.5, -0.5), (-0.5, 0.5), (0.5, 0.5), (0.5, -0.5), (-1, 1), (1, 1), (1, -1), (-1, -1)]
NUM_TEST_POINTS = len(TEST_POINTS)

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

root_directory = 'Experimental results/Processed results'

csv_files = [['With beta/Results/predicted_px_abs_vector_with_beta.csv',
              'With beta/Results/predicted_px_mean_vector_with_beta.csv',
              'With beta/Results/predicted_px_std_vector_with_beta.csv',
              'With beta/Results/predicted_py_abs_vector_with_beta.csv',
              'With beta/Results/predicted_py_mean_vector_with_beta.csv',
              'With beta/Results/predicted_py_std_vector_with_beta.csv'],
             ['Without beta/Results/predicted_px_abs_vector_without_beta.csv',
              'Without beta/Results/predicted_px_mean_vector_without_beta.csv',
              'Without beta/Results/predicted_px_std_vector_without_beta.csv',
              'Without beta/Results/predicted_py_abs_vector_without_beta.csv',
              'Without beta/Results/predicted_py_mean_vector_without_beta.csv',
              'Without beta/Results/predicted_py_std_vector_without_beta.csv']]


def parseUntilSlash(input_string):
    # Find the index of the first '/' character
    slash_index = input_string.find('/')

    if slash_index != -1:
        # Return the substring up to the first '/'
        return input_string[:slash_index]
    else:
        # If '/' is not found, return the entire input string
        return input_string


def csvFileToNumpyArray(file_path):
    with open(file_path, 'r') as file:
        # Read the contents of the file and split it into values based on commas
        values = file.read().strip().split(',')

        # Convert the values to a list of floats
        data = [float(val) for val in values]

        # Convert the list to a numpy array
        numpy_array = np.array(data)

        return numpy_array


def euclideanDistance(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


def plotResults(windowTitle, filePath, fileName, predicted_px_mean, predicted_py_mean, px_std, py_std, numPoints, points, colors):
    predictionsPlotter = PredictionsPlotter()
    predictionsPlotter.setPlotTitle(windowTitle)

    accumulatedDistance = 0
    accumulatedEllipseArea = 0

    for i in range(0, numPoints):
        point = (predicted_px_mean[i], predicted_py_mean[i])
        predictionsPlotter.plotEllipse(point, px_std[i], py_std[i], colors[i])
        predictionsPlotter.drawVector(points[i], point, colors[i], f"Point {i + 1}")

        # Calculate the Euclidean distance and add it to the accumulated distance
        distance = euclideanDistance(points[i], point)
        accumulatedDistance += distance

        # Calculate the area of the ellipse and add it to the accumulated ellipse area
        area = math.pi * px_std[i] * py_std[i]
        accumulatedEllipseArea += area

    avgDistance = accumulatedDistance / numPoints
    avgEllipseArea = accumulatedEllipseArea / numPoints

    resultsDAO = ResultsDAO()
    resultsDAO.addNewFile(filePath, "avgDistance.csv", [avgDistance])
    resultsDAO.addNewFile(filePath, "avgEllipseArea.csv", [avgEllipseArea])

    # Show the legend outside the plot
    plt.legend(loc='upper left', bbox_to_anchor=(1, 1))

    # Show the plot
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)

    # plt.show()

    plt.savefig(os.path.join(filePath, fileName) + '.png', dpi=700, bbox_inches='tight')
    plt.savefig(os.path.join(filePath, fileName) + '.pgf', dpi=700, bbox_inches='tight')


for user_folder in os.listdir(root_directory):
    user_path = os.path.join(root_directory, user_folder)
    if os.path.isdir(user_path):

        for type_folder in os.listdir(user_path):
            type_path = os.path.join(user_path, type_folder)
            if os.path.isdir(type_path):
                for i in range(0, len(csv_files)):
                    predicted_px_abs_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][0]))
                    predicted_px_mean_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][1]))
                    predicted_px_std_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][2]))
                    predicted_py_abs_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][3]))
                    predicted_py_mean_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][4]))
                    predicted_py_std_vector = csvFileToNumpyArray(os.path.join(type_path, csv_files[i][5]))

                    filePath = os.path.join(root_directory, user_folder, type_folder, parseUntilSlash(csv_files[i][0]))

                    if type_folder == "Calibration":
                        numPoints = NUM_CALIBRATION_PONTS
                        points = CALIBRATION_POINTS
                        colors = CALIBRATION_COLORS

                        latexManager = LaTeXManager()
                        latexManager.writeLaTeXTable(filePath, type_folder.lower() + "_" + parseUntilSlash(
                            csv_files[i][0]).replace(" ", '_').lower() + ".tex",
                                                     predicted_px_mean_vector, predicted_py_mean_vector,
                                                     predicted_px_std_vector, predicted_py_std_vector,
                                                     predicted_px_abs_vector, predicted_py_abs_vector)
                    else:
                        numPoints = NUM_TEST_POINTS
                        points = TEST_POINTS
                        colors = TEST_COLORS

                    plotResults(type_folder + " results " + parseUntilSlash(csv_files[i][0]).lower(), filePath,
                                parseUntilSlash(csv_files[i][0]).replace(" ", '_').lower(),
                                predicted_px_mean_vector, predicted_py_mean_vector,
                                predicted_px_std_vector, predicted_py_std_vector,
                                numPoints, points, colors)
