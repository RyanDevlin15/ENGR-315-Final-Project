import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

"""
Question 1: How do force and torque magnitudes vary over time as the rover traverses the course?
"""

"""
Units of Collected Data:

Timestamps: seconds (s) / converted from nanoseconds (ns)
Orientation: radians (rad)
Angular Velocity: radians per second (rad/s)
Linear Acceleration: meters per second squared (m/s^2)
Force: Newtons (N)
Torque: Newton-meters (Nm)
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

# Calculate force magnitudes for each wheel
FL_Force_Magnitude = np.sqrt(FL['Force_X']**2 + FL['Force_Y']**2 + FL['Force_Z']**2)
CL_Force_Magnitude = np.sqrt(CL['Force_X']**2 + CL['Force_Y']**2 + CL['Force_Z']**2)
BL_Force_Magnitude = np.sqrt(BL['Force_X']**2 + BL['Force_Y']**2 + BL['Force_Z']**2)
FR_Force_Magnitude = np.sqrt(FR['Force_X']**2 + FR['Force_Y']**2 + FR['Force_Z']**2)
CR_Force_Magnitude = np.sqrt(CR['Force_X']**2 + CR['Force_Y']**2 + CR['Force_Z']**2)
BR_Force_Magnitude = np.sqrt(BR['Force_X']**2 + BR['Force_Y']**2 + BR['Force_Z']**2)

"""FL.plot(x='Timestamp', y='Force_X', 
        title='Front Left Wheel Force X over Time', xlabel='Time (s)', ylabel='Force (N)', 
        figsize=(10, 6), grid=True)

plt.figure(figsize=(10, 6))
plt.plot(FL['Timestamp'], FL_Force_Magnitude)
plt.title('Front Left Wheel Force Magnitude over Time')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.grid()

plt.show()"""