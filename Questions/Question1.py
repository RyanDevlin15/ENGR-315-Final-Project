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

# Group timestamps into 1-second intervals
FL_Time_Bin = FL['Timestamp'].astype(int)
CL_Time_Bin = CL['Timestamp'].astype(int)
BL_Time_Bin = BL['Timestamp'].astype(int)
FR_Time_Bin = FR['Timestamp'].astype(int)
CR_Time_Bin = CR['Timestamp'].astype(int)
BR_Time_Bin = BR['Timestamp'].astype(int)

# Calculate average and maximum force magnitude
FL_Averaged = FL_Force_Magnitude.groupby(FL_Time_Bin).mean()
FL_Maximum = FL_Force_Magnitude.groupby(FL_Time_Bin).max()
CL_Averaged = CL_Force_Magnitude.groupby(CL_Time_Bin).mean()
CL_Maximum = CL_Force_Magnitude.groupby(CL_Time_Bin).max()
BL_Averaged = BL_Force_Magnitude.groupby(BL_Time_Bin).mean()
BL_Maximum = BL_Force_Magnitude.groupby(BL_Time_Bin).max()
FR_Averaged = FR_Force_Magnitude.groupby(FR_Time_Bin).mean()
FR_Maximum = FR_Force_Magnitude.groupby(FR_Time_Bin).max()
CR_Averaged = CR_Force_Magnitude.groupby(CR_Time_Bin).mean()
CR_Maximum = CR_Force_Magnitude.groupby(CR_Time_Bin).max()
BR_Averaged = BR_Force_Magnitude.groupby(BR_Time_Bin).mean()
BR_Maximum = BR_Force_Magnitude.groupby(BR_Time_Bin).max()

plt.figure(figsize=(10, 6))
plt.plot(FL_Averaged.index, FL_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(FL_Maximum.index, FL_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Front Left Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.figure(figsize=(10, 6))
plt.plot(CL_Averaged.index, CL_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(CL_Maximum.index, CL_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Center Left Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.figure(figsize=(10, 6))
plt.plot(BL_Averaged.index, BL_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(BL_Maximum.index, BL_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Back Left Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.figure(figsize=(10, 6))
plt.plot(FR_Averaged.index, FR_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(FR_Maximum.index, FR_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Front Right Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.figure(figsize=(10, 6))
plt.plot(CR_Averaged.index, CR_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(CR_Maximum.index, CR_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Center Right Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.figure(figsize=(10, 6))
plt.plot(BR_Averaged.index, BR_Averaged.values, label='Average Force', linewidth=1.5)
plt.plot(BR_Maximum.index, BR_Maximum.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)
plt.title('Back Right Wheel Average and Maximum Force Magnitude')
plt.xlabel('Time (s)')
plt.ylabel('Force (N)')
plt.legend()
plt.grid(True)

plt.show()
plt.show()