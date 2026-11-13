import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sys
import importlib.util
import scipy.stats as stats
from pathlib import Path
# from scipy.stats import pearsonr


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

"""
Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?
"""

# Call read_data to read the CSV files for the front left (FL), back left (BL), front right (FR), back right (BR) wheels, and the IMU data.
Data_Directory = Project_Directory / "Data"
FL = fn.read_data(str(Data_Directory / "FTS_FL_CORRECTED.csv"))
BL = fn.read_data(str(Data_Directory / "FTS_BL_CORRECTED.csv"))
FR = fn.read_data(str(Data_Directory / "FTS_FR_CORRECTED.csv"))
BR = fn.read_data(str(Data_Directory / "FTS_BR_CORRECTED.csv"))
IMU = fn.read_data(str(Data_Directory / "IMU.csv"))

# Call convert_timestamps to convert the timestamps in each DataFrame from nanoseconds to seconds and reset them to start from zero.
FL = fn.convert_timestamps(FL)
BL = fn.convert_timestamps(BL)
FR = fn.convert_timestamps(FR)
BR = fn.convert_timestamps(BR)
IMU = fn.convert_timestamps(IMU)

# Obtain and store Torque_Y measurements for the torques of the FL, FR, BL, and BR wheels
FL_Torque_Magnitude = fn.calculate_magnitude(FL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BL_Torque_Magnitude = fn.calculate_magnitude(BL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
FR_Torque_Magnitude = fn.calculate_magnitude(FR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BR_Torque_Magnitude = fn.calculate_magnitude(BR, ['Torque_X', 'Torque_Y', 'Torque_Z'])

# Group timestamps into 1-second intervals
FL_Time_Bin = fn.group_timestamps(FL)
BL_Time_Bin = fn.group_timestamps(BL)
FR_Time_Bin = fn.group_timestamps(FR)
BR_Time_Bin = fn.group_timestamps(BR)

# Obtain and store Angle_Y measurements for pitch
IMU_Pitch = fn.calculate_angle(IMU, "Angle_Y")

# Convert the pitch angle from radians to degrees and index it by the corresponding timestamps
IMU_Pitch_Degrees = pd.Series(np.degrees(IMU_Pitch).to_numpy(), index=IMU['Timestamp'])

# Calculate torque magnitudes for each wheel
FL_Torque_Magnitude = fn.calculate_magnitude(FL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BL_Torque_Magnitude = fn.calculate_magnitude(BL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
FR_Torque_Magnitude = fn.calculate_magnitude(FR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BR_Torque_Magnitude = fn.calculate_magnitude(BR, ['Torque_X', 'Torque_Y', 'Torque_Z'])

# Calculate average and maximum torque magnitude
FL_Averaged_T, FL_Maximum_T = fn.calculate_average_maximum(FL_Torque_Magnitude, FL_Time_Bin)
BL_Averaged_T, BL_Maximum_T = fn.calculate_average_maximum(BL_Torque_Magnitude, BL_Time_Bin)
FR_Averaged_T, FR_Maximum_T = fn.calculate_average_maximum(FR_Torque_Magnitude, FR_Time_Bin)
BR_Averaged_T, BR_Maximum_T = fn.calculate_average_maximum(BR_Torque_Magnitude, BR_Time_Bin)       

# Plotting average and maximum torque magnitudes and pitch for each wheel
fn.plot_average_maximum_with_pitch(FL_Averaged_T, FL_Maximum_T, IMU_Pitch_Degrees,
                        'Front Left Wheel Average and Maximum Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
fn.plot_average_maximum_with_pitch(BL_Averaged_T, BL_Maximum_T,IMU_Pitch_Degrees,
                        'Back Left Wheel Average and Maximum Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
fn.plot_average_maximum_with_pitch(FR_Averaged_T, FR_Maximum_T,IMU_Pitch_Degrees,
                        'Front Right Wheel Average and Maximum Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
fn.plot_average_maximum_with_pitch(BR_Averaged_T, BR_Maximum_T,IMU_Pitch_Degrees,
                        'Back Right Wheel Average and Maximum Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')


# Use polyfit for linear regression: 
# np.polyfit( deg=1)



# Calculate the correlation coefficient between pitch angle and torque for each wheel

pitch_binned = IMU_Pitch_Degrees.groupby(np.floor(IMU_Pitch_Degrees.index)).mean()


FL_correlation, _ = stats.pearsonr(IMU_Pitch_Degrees.loc[FL_Time_Bin.index], FL_Averaged_T, alternative='two-sided')
BL_correlation, _ = stats.pearsonr(IMU_Pitch_Degrees.loc[BL_Time_Bin.index], BL_Averaged_T, alternative='two-sided')
FR_correlation, _ = stats.pearsonr(IMU_Pitch_Degrees.loc[FR_Time_Bin.index], FR_Averaged_T, alternative='two-sided')
BR_correlation, _ = stats.pearsonr(IMU_Pitch_Degrees.loc[BR_Time_Bin.index], BR_Averaged_T, alternative='two-sided')

# Print the correlation coefficients
print(f"Correlation between pitch angle and front left wheel torque: {FL_correlation:.4f}")
print(f"Correlation between pitch angle and back left wheel torque: {BL_correlation:.4f}")
print(f"Correlation between pitch angle and front right wheel torque: {FR_correlation:.4f}")
print(f"Correlation between pitch angle and back right wheel torque: {BR_correlation:.4f}")

# Show all plots
# plt.show()