"""-----------------------------------------------------------------------------------------------------------------------------------
ResultsStatsWindow.py
-----------------------------------------------------------------------------------------------------------------------------------"""
from View.Views.ResultsStatsView import ResultsStatsView

'''+++++++++++++
External imports
+++++++++++++'''
import sys
from PyQt6 import QtWidgets
import pandas as pd
from PyQt6.QtWidgets import QTableWidgetItem, QMessageBox
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

'''++++++++++++
Project imports
++++++++++++'''


class ResultsStatsWindow(QtWidgets.QWidget):
    def __init__(self, windowTitle):
        super().__init__()
        self.ui = ResultsStatsView(windowTitle)
        self.ui.setupUi(self)

        self.controller = None

    def setController(self, controller):
        self.controller = controller
        self.ui.exitButton.clicked.connect(self.controller.onExitButtonClicked)

    def populateTable(self, dataframe):
        num_rows, num_cols = dataframe.shape
        self.ui.table.setRowCount(num_rows)
        self.ui.table.setColumnCount(num_cols)

        # Set the horizontal header labels
        header_labels = list(dataframe.columns)
        self.ui.table.setHorizontalHeaderLabels(header_labels)

        # Populate the table with data
        for row in range(num_rows):
            for col in range(num_cols):
                item = QTableWidgetItem(str(dataframe.iat[row, col]))
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                item.setFont(QFont("Arial", 14))
                self.ui.table.setItem(row, col, item)

    def showNoAttemptsFoundError(self):
        QMessageBox.information(self, "Error", "No attempts found!\n")

if __name__ == "__main__":
    def style_data(dataframe):
        # Create a Pandas Styler object
        styler = dataframe.style

        # Apply styling options
        styler = styler.set_properties(**{
            'background-color': 'lightblue',
            'color': 'black',
            'border': '1px solid black'
        })

        return styler


    app = QtWidgets.QApplication(sys.argv)
    window = ResultsStatsWindow(ResultsStatsView("Calibration results stats"))

    # Create a sample DataFrame (replace this with your actual data)
    sample_data = {
        "Attempt ID": [1, 2, 3],
        "User name": ["User1", "User2", "User3"],
        "Rounds No.": [4, 5, 6],
        "Points No.": [10, 12, 15],
        "Samples/point No.": [50, 60, 70],
        "Distance (cm)": [100, 110, 120],
        "Screen": ["Screen1", "Screen2", "Screen3"],
        "Camera": ["Camera1", "Camera2", "Camera3"],
        "Prediction method": ["Method1", "Method2", "Method3"]
    }

    # Convert the sample data to a DataFrame
    df = pd.DataFrame(sample_data)

    df.to_csv('data.csv', index=False)  # Save to CSV file without the index

    styled_df = style_data(df)

    df.to_excel('data.xlsx', index=False)  # Save to an Excel file without the index

    # Call the populateTable function to display the DataFrame
    window.populateTable(df)

    window.show()

    sys.exit(app.exec())
