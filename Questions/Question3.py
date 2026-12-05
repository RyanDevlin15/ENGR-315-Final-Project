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

# Trim the data to the recommended traverse boundary for analysis, which is between timestamps 1689876177 and 1689877343 nanoseconds.
start, end = 1689876177 * 10**9, 1689877343 * 10**9 # These are the timestamps recommended for analysis in the dataset documentation
FL, BL, FR, BR, IMU = [df[df['Timestamp'].between(start, end)].reset_index(drop=True)
                       for df in (FL, BL, FR, BR, IMU)]

# Call convert_timestamps to convert the timestamps in each DataFrame from nanoseconds to seconds and reset them to start from zero.
FL = fn.convert_timestamps(FL)
BL = fn.convert_timestamps(BL)
FR = fn.convert_timestamps(FR)
BR = fn.convert_timestamps(BR)
IMU = fn.convert_timestamps(IMU)

# Group timestamps into 1-second intervals
FL_Time_Bin = fn.group_timestamps(FL)
BL_Time_Bin = fn.group_timestamps(BL)
FR_Time_Bin = fn.group_timestamps(FR)
BR_Time_Bin = fn.group_timestamps(BR)

# Obtain and store Angle_Y measurements for pitch
IMU_Pitch = fn.calculate_angle(IMU, "Angle_Y")

# Convert the pitch angle from radians to degrees and average it over 1-second intervals
IMU_Pitch_Degrees = pd.Series(np.degrees(IMU_Pitch).to_numpy(), index=IMU.index)
Pitch_Averaged = IMU_Pitch_Degrees.groupby(fn.group_timestamps(IMU)).mean()  # Average pitch for each time bin

wheels = {'Front Left': FL, 'Front Right': FR, 'Back Left': BL, 'Back Right': BR}
fn.plot_torque_vs_pitch(wheels, Pitch_Averaged)

plt.show()

raw = pd.read_csv(Data_Directory / "IMU.csv")
for label, start, end in [("climb", 1689876226013024879, 1689876246753185379),
                          ("descent", 1689876481015182118, 1689876501753761179)]:
    part = raw[raw['Timestamp'].between(start, end)]
    print(label, np.degrees(part['Angle_Y']).mean(), len(part))


# # Convert the pitch angle from radians to degrees and index it by the corresponding timestamps
# IMU_Pitch_Degrees = pd.Series(np.degrees(IMU_Pitch).to_numpy(), index=IMU['Timestamp'])

# # Group the IMU timestamps into 1-second intervals
# IMU_Time_Bin = fn.group_timestamps(IMU)
# Pitch_By_Row = pd.Series(np.degrees(IMU_Pitch).to_numpy(), index=IMU.index)
# Pitch_Averaged, _ = fn.calculate_average_maximum(Pitch_By_Row, IMU_Time_Bin)

# # Calculate torque magnitudes for each wheel
# FL_Torque_Y = fn.calculate_magnitude(FL, ['Torque_Y'])
# BL_Torque_Y = fn.calculate_magnitude(BL, ['Torque_Y'])
# FR_Torque_Y = fn.calculate_magnitude(FR, ['Torque_Y'])
# BR_Torque_Y = fn.calculate_magnitude(BR, ['Torque_Y'])

# # Calculate average and maximum torque magnitude
# FL_Averaged_T, FL_Maximum_T = fn.calculate_average_maximum(FL_Torque_Y, FL_Time_Bin)
# BL_Averaged_T, BL_Maximum_T = fn.calculate_average_maximum(BL_Torque_Y, BL_Time_Bin)
# FR_Averaged_T, FR_Maximum_T = fn.calculate_average_maximum(FR_Torque_Y, FR_Time_Bin)
# BR_Averaged_T, BR_Maximum_T = fn.calculate_average_maximum(BR_Torque_Y, BR_Time_Bin)

# # Plotting average and maximum torque magnitudes and pitch for each wheel
# fn.plot_average_maximum_with_pitch(FL_Averaged_T, FL_Maximum_T, IMU_Pitch_Degrees,
#                         'Front Left Wheel Y-Axis Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
# fn.plot_average_maximum_with_pitch(BL_Averaged_T, BL_Maximum_T,IMU_Pitch_Degrees,
#                         'Back Left Wheel Y-Axis Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
# fn.plot_average_maximum_with_pitch(FR_Averaged_T, FR_Maximum_T,IMU_Pitch_Degrees,
#                         'Front Right Wheel Y-Axis Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')
# fn.plot_average_maximum_with_pitch(BR_Averaged_T, BR_Maximum_T,IMU_Pitch_Degrees,
#                         'Back Right Wheel Y-Axis Torque vs. Pitch','Torque (N·m)','Pitch (degrees)')


# # Use polyfit for linear regression to find slope and r (correlation coefficient) values: 

# for name, df in {'FL': FL, 'BL': BL, 'FR': FR, 'BR': BR}.items():
#     Torque_Averaged = df['Torque_Y'].groupby(fn.group_timestamps(df)).mean()  # Average Torque_Y for each time bin
#     data = pd.concat([Pitch_Averaged, Torque_Averaged], axis=1, keys=['pitch', 'torque']).dropna() # Keep only time bins that have both pitch and torque

#     slope, intercept = np.polyfit(data['pitch'], data['torque'], deg=1)
#     r, p = stats.pearsonr(data['pitch'], data['torque'])
#     print(f"{name}: slope={slope:.4f} N·m/deg, intercept={intercept:.4f}, r={r:.3f}")

# plt.show()