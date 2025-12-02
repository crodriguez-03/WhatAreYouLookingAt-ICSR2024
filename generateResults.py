import os
import numpy as np

from Model.persistence.ResultsDAO import ResultsDAO

# Define the root directory where your experimental results are stored:
root_directory = 'Experimental results/User results'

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


def csvFileToNumpyArray(file_path):
    with open(file_path, 'r') as file:
        # Read the contents of the file and split it into values based on commas
        values = file.read().strip().split(',')

        # Convert the values to a list of floats
        data = [float(val) for val in values]

        # Convert the list to a numpy array
        numpy_array = np.array(data)

        return numpy_array


def parseUntilSlash(input_string):
    # Find the index of the first '/' character
    slash_index = input_string.find('/')

    if slash_index != -1:
        # Return the substring up to the first '/'
        return input_string[:slash_index]
    else:
        # If '/' is not found, return the entire input string
        return input_string


resultsDAO = ResultsDAO()

for user_folder in os.listdir(root_directory):
    user_path = os.path.join(root_directory, user_folder)
    if os.path.isdir(user_path):

        for type_folder in os.listdir(user_path):
            type_path = os.path.join(user_path, type_folder)
            if os.path.isdir(type_path):

                for i in range(0, len(csv_files)):
                    for csv_file_name in csv_files[i]:
                        vectors = []

                        # Create an empty list to store dataframes for each timestamp
                        for timestamp_folder in os.listdir(type_path):
                            timestamp_path = os.path.join(type_path, timestamp_folder)
                            if os.path.isdir(timestamp_path):
                                csv_file_path = os.path.join(timestamp_path, csv_file_name)

                                if os.path.exists(csv_file_path):
                                    vector = csvFileToNumpyArray(csv_file_path)
                                    vectors.append(vector)

                        vectors = np.vstack(vectors)
                        average_vector = np.mean(vectors, axis=0)

                        filePath = os.path.join("Experimental results", "Processed results", user_folder, type_folder)
                        resultsDAO.addNewFile(filePath, csv_file_name, average_vector)
