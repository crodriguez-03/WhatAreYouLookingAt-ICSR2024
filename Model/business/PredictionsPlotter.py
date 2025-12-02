"""-----------------------------------------------------------------------------------------------------------------------------------
PredictionsPlotter.py
-----------------------------------------------------------------------------------------------------------------------------------"""

'''+++++++++++++
External imports
+++++++++++++'''
import numpy as np
import matplotlib.pyplot as plt


class PredictionsPlotter:
    def __init__(self):
        self.fig, self.ax = plt.subplots(figsize=(12, 7))

        # Label x-axis with 'px' and make it italics
        self.ax.set_xlabel(r'$px$', fontweight='bold')

        # Label y-axis with 'py' and make it italics
        self.ax.set_ylabel(r'$py$', fontweight='bold')

    """*********************************************************************
    *Name: configureWindow
    *Function: Function to configure the window of the plot.
    *Parameters: self:
    *Return: -
    *********************************************************************"""

    def setPlotTitle(self, title):
        self.fig.canvas.manager.set_window_title(title)
        self.ax.set_title(title, fontweight='bold')

    """*********************************************************************
    *Name: plotEllipse
    *Function: Function to plot an ellipse on the screen.
    *Parameters: self:
                 point: coordinates of the point (x, y)
                 major_axis: major axis of the ellipse
                 minor_axis: minor axis of the ellipse
                 color: string to represent the color of the ellipse
                 num_points: number of points of the ellipse
    *Return: -
    *********************************************************************"""

    def plotEllipse(self, point, major_axis, minor_axis, color, num_points=100):
        angles = np.linspace(0, 2 * np.pi, num_points)
        x = point[0] + major_axis * np.cos(angles)
        y = point[1] + minor_axis * np.sin(angles)

        # Fill the ellipse with color and adjust transparency
        self.ax.fill(x, y, alpha=0.3, color=color, edgecolor='none')

        # Plot the center as a cross
        self.ax.scatter(point[0], point[1], marker='x', color='black', s=30, linewidths=1)

    def drawVector(self, start_point, end_point, color, label):
        # Unpack the coordinates of the start and end points
        x_start, y_start = start_point
        x_end, y_end = end_point

        # Calculate the components of the vector
        dx = x_end - x_start
        dy = y_end - y_start

        # Plot the vector
        plt.quiver(x_start, y_start, dx, dy, angles='xy', scale_units='xy', scale=1, color=color, linewidth=0.5, label=label)
