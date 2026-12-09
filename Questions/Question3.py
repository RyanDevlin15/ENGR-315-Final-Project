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