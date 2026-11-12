import sys
from pathlib import Path
import importlib.util

# Add the "Extra Files" directory to the system path to import Function.py
Project_Directory = Path(__file__).resolve().parent.parent
sys.path.append(str(Project_Directory / "Extra Files"))

# Import the Function module from the "Extra Files" directory
Function_Path = Project_Directory / "Extra Files" / "Function.py"
Function_Spec = importlib.util.spec_from_file_location("Function", Function_Path)
if Function_Spec is None or Function_Spec.loader is None:
    raise ImportError(f"Could not load Function module from {Function_Path}")
fn = importlib.util.module_from_spec(Function_Spec)
Function_Spec.loader.exec_module(fn)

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

# Read data
FL = fn.read_data("Data/FTS_FL_CORRECTED.csv")
CL = fn.read_data("Data/FTS_CL_CORRECTED.csv")
BL = fn.read_data("Data/FTS_BL_CORRECTED.csv")
FR = fn.read_data("Data/FTS_FR_CORRECTED.csv")
CR = fn.read_data("Data/FTS_CR_CORRECTED.csv")
BR = fn.read_data("Data/FTS_BR_CORRECTED.csv")
IMU = fn.read_data("Data/IMU.csv")
GNSS = fn.read_data("Data/GNSS.csv")

# Convert timestamps from nanoseconds to seconds and reset to start from zero
FL = fn.convert_timestamps(FL)
CL = fn.convert_timestamps(CL)
BL = fn.convert_timestamps(BL)
FR = fn.convert_timestamps(FR)
CR = fn.convert_timestamps(CR)
BR = fn.convert_timestamps(BR)
IMU = fn.convert_timestamps(IMU)
GNSS = fn.convert_timestamps(GNSS)

# Calculate force magnitudes for each wheel
FL_Force_Magnitude = fn.calculate_magnitude(FL, ['Force_X', 'Force_Y', 'Force_Z'])
CL_Force_Magnitude = fn.calculate_magnitude(CL, ['Force_X', 'Force_Y', 'Force_Z'])
BL_Force_Magnitude = fn.calculate_magnitude(BL, ['Force_X', 'Force_Y', 'Force_Z'])
FR_Force_Magnitude = fn.calculate_magnitude(FR, ['Force_X', 'Force_Y', 'Force_Z'])
CR_Force_Magnitude = fn.calculate_magnitude(CR, ['Force_X', 'Force_Y', 'Force_Z'])
BR_Force_Magnitude = fn.calculate_magnitude(BR, ['Force_X', 'Force_Y', 'Force_Z'])

# Calculate torque magnitudes for each wheel
FL_Torque_Magnitude = fn.calculate_magnitude(FL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
CL_Torque_Magnitude = fn.calculate_magnitude(CL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BL_Torque_Magnitude = fn.calculate_magnitude(BL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
FR_Torque_Magnitude = fn.calculate_magnitude(FR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
CR_Torque_Magnitude = fn.calculate_magnitude(CR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BR_Torque_Magnitude = fn.calculate_magnitude(BR, ['Torque_X', 'Torque_Y', 'Torque_Z'])

# Group timestamps into 1-second intervals
FL_Time_Bin = fn.group_timestamps(FL)
CL_Time_Bin = fn.group_timestamps(CL)
BL_Time_Bin = fn.group_timestamps(BL)
FR_Time_Bin = fn.group_timestamps(FR)
CR_Time_Bin = fn.group_timestamps(CR)
BR_Time_Bin = fn.group_timestamps(BR)

# Calculate average and maximum force magnitude
FL_Averaged_M, FL_Maximum_M = fn.calculate_average_maximum(FL_Force_Magnitude, FL_Time_Bin)
CL_Averaged_M, CL_Maximum_M = fn.calculate_average_maximum(CL_Force_Magnitude, CL_Time_Bin)
BL_Averaged_M, BL_Maximum_M = fn.calculate_average_maximum(BL_Force_Magnitude, BL_Time_Bin)
FR_Averaged_M, FR_Maximum_M = fn.calculate_average_maximum(FR_Force_Magnitude, FR_Time_Bin)
CR_Averaged_M, CR_Maximum_M = fn.calculate_average_maximum(CR_Force_Magnitude, CR_Time_Bin)
BR_Averaged_M, BR_Maximum_M = fn.calculate_average_maximum(BR_Force_Magnitude, BR_Time_Bin)

# Calculate average and maximum torque magnitude
FL_Averaged_T, FL_Maximum_T = fn.calculate_average_maximum(FL_Torque_Magnitude, FL_Time_Bin)
CL_Averaged_T, CL_Maximum_T = fn.calculate_average_maximum(CL_Torque_Magnitude, CL_Time_Bin)
BL_Averaged_T, BL_Maximum_T = fn.calculate_average_maximum(BL_Torque_Magnitude, BL_Time_Bin)
FR_Averaged_T, FR_Maximum_T = fn.calculate_average_maximum(FR_Torque_Magnitude, FR_Time_Bin)
CR_Averaged_T, CR_Maximum_T = fn.calculate_average_maximum(CR_Torque_Magnitude, CR_Time_Bin)
BR_Averaged_T, BR_Maximum_T = fn.calculate_average_maximum(BR_Torque_Magnitude, BR_Time_Bin)       

# Plotting average and maximum force and torque magnitudes for each wheel
fn.plot_average_maximum(FL_Averaged_M, FL_Maximum_M, FL_Averaged_T, FL_Maximum_T,
                      'Front Left Wheel Average and Maximum Force Magnitude', 'Force (N)', 
                        'Front Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
fn.plot_average_maximum(CL_Averaged_M, CL_Maximum_M, CL_Averaged_T, CL_Maximum_T,
                      'Center Left Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Center Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
fn.plot_average_maximum(BL_Averaged_M, BL_Maximum_M, BL_Averaged_T, BL_Maximum_T,
                      'Back Left Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Back Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
fn.plot_average_maximum(FR_Averaged_M, FR_Maximum_M, FR_Averaged_T, FR_Maximum_T,
                      'Front Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Front Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
fn.plot_average_maximum(CR_Averaged_M, CR_Maximum_M, CR_Averaged_T, CR_Maximum_T,
                      'Center Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Center Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
fn.plot_average_maximum(BR_Averaged_M, BR_Maximum_M, BR_Averaged_T, BR_Maximum_T,
                      'Back Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Back Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')

# Calculate statistics for each wheel's force and torque magnitudes
FL_Stats = fn.calculate_statistics(FL_Force_Magnitude, FL_Torque_Magnitude)
CL_Stats = fn.calculate_statistics(CL_Force_Magnitude, CL_Torque_Magnitude)
BL_Stats = fn.calculate_statistics(BL_Force_Magnitude, BL_Torque_Magnitude)
FR_Stats = fn.calculate_statistics(FR_Force_Magnitude, FR_Torque_Magnitude)
CR_Stats = fn.calculate_statistics(CR_Force_Magnitude, CR_Torque_Magnitude)
BR_Stats = fn.calculate_statistics(BR_Force_Magnitude, BR_Torque_Magnitude)

# Create a DataFrame to display the statistics for all wheels
Stats_Table = pd.DataFrame(
    [FL_Stats, CL_Stats, BL_Stats, FR_Stats, CR_Stats, BR_Stats],
    index=['Front Left', 'Center Left', 'Back Left', 'Front Right', 'Center Right', 'Back Right']
)

print(Stats_Table.round(3).to_string())

# Shift coordinates relative to starting position
GNSS_Easting = GNSS['UTM_Easting'] - GNSS['UTM_Easting'].iloc[0]
GNSS_Northing = GNSS['UTM_Northing'] - GNSS['UTM_Northing'].iloc[0]

# Times to mark (seconds)
Marker_Times = [0, 200, 400, 600, 800, 1000, 1200]

# Plot rover trajectory with timestamp and altitude markers
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

# LEFT GRAPH: Rover trajectory with timestamp markers
ax1.plot(GNSS_Easting, GNSS_Northing, label='Rover Trajectory')

for t in Marker_Times:

  index = (GNSS['Timestamp'] - t).abs().idxmin()

  x = GNSS_Easting.loc[index]
  y = GNSS_Northing.loc[index]

  ax1.scatter(x, y, s=60, label=f'{t} s', zorder=5)
  ax1.annotate(f'{t} s', (x, y), xytext=(8, 5), textcoords='offset points')

ax1.set_title('Rover Trajectory with Timestamp Markers')
ax1.set_xlabel('East-West Distance (m)')
ax1.set_ylabel('North-South Distance (m)')
ax1.axis('equal')
ax1.grid(True)
ax1.legend()

# RIGHT GRAPH: Rover trajectory with 20 altitude markers
ax2.plot(GNSS_Easting, GNSS_Northing, label='Rover Trajectory')

Altitude_Indices = np.linspace(0, len(GNSS) - 1, 20, dtype=int)

for index in Altitude_Indices:

  x = GNSS_Easting.iloc[index]
  y = GNSS_Northing.iloc[index]
  altitude = GNSS['Altitude'].iloc[index]

  ax2.scatter(x, y, s=60, zorder=5)
  ax2.annotate(f'{altitude:.1f} m', (x, y), xytext=(8, 5), textcoords='offset points')

ax2.set_title('Rover Trajectory with Altitude Markers')
ax2.set_xlabel('East-West Distance (m)')
ax2.set_ylabel('North-South Distance (m)')
ax2.axis('equal')
ax2.grid(True)
ax2.legend()

plt.tight_layout()

# Find local maximums for force and torque magnitudes for each wheel
Force_Peaks = []
Torque_Peaks = []

Force_Threshold = 50
Torque_Threshold = 7

# Create a dictionary to hold wheel data and their corresponding force and torque magnitudes
Wheel_Data = {
    'FL': (FL, FL_Force_Magnitude, FL_Torque_Magnitude),
    'CL': (CL, CL_Force_Magnitude, CL_Torque_Magnitude),
    'BL': (BL, BL_Force_Magnitude, BL_Torque_Magnitude),
    'FR': (FR, FR_Force_Magnitude, FR_Torque_Magnitude),
    'CR': (CR, CR_Force_Magnitude, CR_Torque_Magnitude),
    'BR': (BR, BR_Force_Magnitude, BR_Torque_Magnitude)
}

# Iterate through each wheel's data to find local maximums for force and torque magnitudes
for wheel, (data, force, torque) in Wheel_Data.items():

    Force_Data = fn.find_local_maximums(data, force, Force_Threshold)
    Force_Data['Wheel'] = wheel
    Force_Peaks.append(Force_Data)

    Torque_Data = fn.find_local_maximums(data, torque, Torque_Threshold)
    Torque_Data['Wheel'] = wheel
    Torque_Peaks.append(Torque_Data)

# Concatenate all force and torque peaks into single DataFrames
Force_Peaks = pd.concat(Force_Peaks, ignore_index=True)
Torque_Peaks = pd.concat(Torque_Peaks, ignore_index=True)

# Plot the rover's trajectory with identified force and torque peaks for each wheel
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'FL', Force_Threshold, Torque_Threshold)
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'CL', Force_Threshold, Torque_Threshold)
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'BL', Force_Threshold, Torque_Threshold)
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'FR', Force_Threshold, Torque_Threshold)
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'CR', Force_Threshold, Torque_Threshold)
fn.plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, 'BR', Force_Threshold, Torque_Threshold)

# Show all plots
plt.show()