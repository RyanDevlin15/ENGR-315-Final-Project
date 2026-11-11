import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import Funcion as fn

"""
Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?
"""

# # Read wheel data
# FL = pd.read_csv("Data/FTS_FL_CORRECTED.csv")
# CL = pd.read_csv("Data/FTS_CL_CORRECTED.csv")
# BL = pd.read_csv("Data/FTS_BL_CORRECTED.csv")
# FR = pd.read_csv("Data/FTS_FR_CORRECTED.csv")
# CR = pd.read_csv("Data/FTS_CR_CORRECTED.csv")
# BR = pd.read_csv("Data/FTS_BR_CORRECTED.csv")

# # Read IMU data
# IMU = pd.read_csv("Data/IMU.csv")

# # Convert timestamps from nanoseconds to seconds
# FL['Timestamp'] *= 1e-9
# CL['Timestamp'] *= 1e-9
# BL['Timestamp'] *= 1e-9
# FR['Timestamp'] *= 1e-9
# CR['Timestamp'] *= 1e-9
# BR['Timestamp'] *= 1e-9
# IMU['Timestamp'] *= 1e-9

# # Reset Timestamps to start from zero
# FL['Timestamp'] -= FL['Timestamp'].min()
# CL['Timestamp'] -= CL['Timestamp'].min()
# BL['Timestamp'] -= BL['Timestamp'].min()
# FR['Timestamp'] -= FR['Timestamp'].min()
# CR['Timestamp'] -= CR['Timestamp'].min()
# BR['Timestamp'] -= BR['Timestamp'].min()
# IMU['Timestamp'] -= IMU['Timestamp'].min()

# Call read_data
FL = fn.read_data("Data/FTS_FL_CORRECTED.csv")
CL = fn.read_data("Data/FTS_CL_CORRECTED.csv")
BL = fn.read_data("Data/FTS_BL_CORRECTED.csv")
FR = fn.read_data("Data/FTS_FR_CORRECTED.csv")
CR = fn.read_data("Data/FTS_CR_CORRECTED.csv")
BR = fn.read_data("Data/FTS_BR_CORRECTED.csv")
IMU = fn.read_data("Data/IMU.csv")

# Call convert_timestamps

# Call reset_timestamps



# Obtain and store Angle_Y measurements for pitch

# Obtain and store Torque_Y measurements for the torques of the FL, FR, BL, and BR wheels

# Generate a scatter-plot to compare the IMU pitch measurements with the wheel torque measurements

# Use polyfit for linear regression: numpy.polyfit(x, y, deg=1)