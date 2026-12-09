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
Question 2: How does force variability compare across each wheel's three measurement axes?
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

# Group the six wheel DataFrames
wheels = [FL, CL, BL, FR, CR, BR]

wheel_names = ["FL", "CL", "BL", "FR", "CR", "BR"]
force_columns = ["Force_X", "Force_Y", "Force_Z"]

# Find means and standard deviation for each wheel
means = []
stdev = []

for wheel in wheels:
    means.append(wheel[force_columns].mean())
    stdev.append(wheel[force_columns].std())

# Create tables with one row for each wheel
means = pd.DataFrame(means, index=wheel_names)
stdev = pd.DataFrame(stdev, index=wheel_names)

# Print results
print(means.round(3))
print(stdev.round(3))
print(stdev.idxmax(axis=1))

# Plot 
stdev.plot(kind="bar")
plt.xlabel("Wheel")
plt.ylabel("Force Standard Deviation (N)")  
plt.title("Force Variability Across Wheels")
plt.legend(["X", "Y", "Z"], title="Axis")
plt.show()