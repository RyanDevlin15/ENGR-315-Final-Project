import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

"""
Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?
"""

# Read wheel data
FL = pd.read_csv("Data/FTS_FL_CORRECTED.csv")
CL = pd.read_csv("Data/FTS_CL_CORRECTED.csv")
BL = pd.read_csv("Data/FTS_BL_CORRECTED.csv")
FR = pd.read_csv("Data/FTS_FR_CORRECTED.csv")
CR = pd.read_csv("Data/FTS_CR_CORRECTED.csv")
BR = pd.read_csv("Data/FTS_BR_CORRECTED.csv")

# Read IMU data
IMU = pd.read_csv("Data/IMU.csv")

# Convert timestamps from nanoseconds to seconds
FL['Timestamp'] *= 1e-9
CL['Timestamp'] *= 1e-9
BL['Timestamp'] *= 1e-9
FR['Timestamp'] *= 1e-9
CR['Timestamp'] *= 1e-9
BR['Timestamp'] *= 1e-9
IMU['Timestamp'] *= 1e-9

# Reset Timestamps to start from zero
FL['Timestamp'] -= FL['Timestamp'].min()
CL['Timestamp'] -= CL['Timestamp'].min()
BL['Timestamp'] -= BL['Timestamp'].min()
FR['Timestamp'] -= FR['Timestamp'].min()
CR['Timestamp'] -= CR['Timestamp'].min()
BR['Timestamp'] -= BR['Timestamp'].min()
IMU['Timestamp'] -= IMU['Timestamp'].min()
