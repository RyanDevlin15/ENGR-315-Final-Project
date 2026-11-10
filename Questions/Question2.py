import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

"""
Question 2: How does force variability compare across each wheel's three measurement axes?
"""

# Find the Data folder relative to this script
data = Path(__file__).resolve().parent.parent / "Data"

# Read wheel data
FL = pd.read_csv(data / "FTS_FL_CORRECTED.csv")
CL = pd.read_csv(data / "FTS_CL_CORRECTED.csv")
BL = pd.read_csv(data / "FTS_BL_CORRECTED.csv")
FR = pd.read_csv(data / "FTS_FR_CORRECTED.csv")
CR = pd.read_csv(data / "FTS_CR_CORRECTED.csv")
BR = pd.read_csv(data / "FTS_BR_CORRECTED.csv")

# Read IMU data
IMU = pd.read_csv(data / "IMU.csv")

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

# Plot 

stdev.plot(kind="bar")
plt.xlabel("Wheel")
plt.ylabel("Force Standard Deviation")  
plt.title("Force Variability Across Wheels")
plt.legend(["X", "Y", "Z"], title="Axis")
plt.show()








