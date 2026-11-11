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
def read_data(file_path):

    return pd.read_csv(file_path)

# Convert timestamps from nanoseconds to seconds and reset to start from zero
def convert_timestamps(df):

    df['Timestamp'] *= 1e-9  # Convert from nanoseconds to seconds
    df['Timestamp'] -= df['Timestamp'].min()  # Reset to start from zero

    return df

# Calculate the magnitudes of a vector given its components
def calculate_magnitude(df, columns):

    return np.sqrt(np.sum(df[columns]**2, axis=1))

# Group timestamps into 1-second intervals
def group_timestamps(df):

    return df['Timestamp'].astype(int)

# Calculate average and maximum values for a given magnitude series
def calculate_average_maximum(magnitude_series, time_bins):

    averaged = magnitude_series.groupby(time_bins).mean() # Calculate the average magnitude for each time bin
    maximum = magnitude_series.groupby(time_bins).max() # Calculate the maximum magnitude for each time bin

    return averaged, maximum

# Plotting function for average and maximum magnitudes
def plot_average_maximum(averaged1, maximum1, averaged2, maximum2, title1, ylabel1, title2, ylabel2):

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=False)

    # First plot
    ax1.plot(averaged1.index, averaged1.values, label='Average Force', linewidth=1.5)
    ax1.plot(maximum1.index, maximum1.values, label='Maximum Force', linewidth=.8, linestyle='--', alpha=0.5)

    # Add horizontal line for mean value of averaged1
    mean_value = averaged1.mean()
    ax1.axhline(mean_value, color='green', linestyle=':', label=f'Mean: {mean_value:.2f}')

    # Add a red dot for the peak value of maximum1
    max_value = maximum1.max()
    max_time = maximum1.idxmax()
    ax1.scatter(max_time, max_value, color='red', zorder=5, label=f'Peak: {max_value:.2f}')

    ax1.set_title(title1)
    ax1.set_ylabel(ylabel1)
    ax1.legend()
    ax1.grid(True)

    # Second plot
    ax2.plot(averaged2.index, averaged2.values, label='Average Torque', linewidth=1.5)
    ax2.plot(maximum2.index, maximum2.values, label='Maximum Torque', linewidth=.8, linestyle='--', alpha=0.5)

    # Add horizontal line for mean value of averaged2
    mean_value = averaged2.mean()
    ax2.axhline(mean_value, color='green', linestyle=':', label=f'Mean: {mean_value:.2f}')

    # Add a blue dot for the peak value of maximum2
    max_value = maximum2.max()
    max_time = maximum2.idxmax()
    ax2.scatter(max_time, max_value, color='red', zorder=5, label=f'Peak: {max_value:.2f}')

    ax2.set_title(title2)
    ax2.set_xlabel('Time (s)')
    ax2.set_ylabel(ylabel2)
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()

# Calculate the mean, standard deviation, maximum, minimum, and median for each wheel's force and torque magnitudes
def calculate_statistics(force, torque):

    statistics = {
        'Force Mean': force.mean(),
        'Force Std': force.std(),
        'Force Maximum': force.max(),
        'Force Minimum': force.min(),
        'Force Median': force.median(),

        'Torque Mean': torque.mean(),
        'Torque Std': torque.std(),
        'Torque Maximum': torque.max(),
        'Torque Minimum': torque.min(),
        'Torque Median': torque.median()
    }

    return statistics

# Read data
FL = read_data("Data/FTS_FL_CORRECTED.csv")
CL = read_data("Data/FTS_CL_CORRECTED.csv")
BL = read_data("Data/FTS_BL_CORRECTED.csv")
FR = read_data("Data/FTS_FR_CORRECTED.csv")
CR = read_data("Data/FTS_CR_CORRECTED.csv")
BR = read_data("Data/FTS_BR_CORRECTED.csv")
IMU = read_data("Data/IMU.csv")

print(FL['Timestamp'].min())
print(CL['Timestamp'].min())
print(BL['Timestamp'].min())

# Convert timestamps from nanoseconds to seconds and reset to start from zero
FL = convert_timestamps(FL)
CL = convert_timestamps(CL)
BL = convert_timestamps(BL)
FR = convert_timestamps(FR)
CR = convert_timestamps(CR)
BR = convert_timestamps(BR)
IMU = convert_timestamps(IMU)

# Calculate force magnitudes for each wheel
FL_Force_Magnitude = calculate_magnitude(FL, ['Force_X', 'Force_Y', 'Force_Z'])
CL_Force_Magnitude = calculate_magnitude(CL, ['Force_X', 'Force_Y', 'Force_Z'])
BL_Force_Magnitude = calculate_magnitude(BL, ['Force_X', 'Force_Y', 'Force_Z'])
FR_Force_Magnitude = calculate_magnitude(FR, ['Force_X', 'Force_Y', 'Force_Z'])
CR_Force_Magnitude = calculate_magnitude(CR, ['Force_X', 'Force_Y', 'Force_Z'])
BR_Force_Magnitude = calculate_magnitude(BR, ['Force_X', 'Force_Y', 'Force_Z'])

# Calculate torque magnitudes for each wheel
FL_Torque_Magnitude = calculate_magnitude(FL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
CL_Torque_Magnitude = calculate_magnitude(CL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BL_Torque_Magnitude = calculate_magnitude(BL, ['Torque_X', 'Torque_Y', 'Torque_Z'])
FR_Torque_Magnitude = calculate_magnitude(FR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
CR_Torque_Magnitude = calculate_magnitude(CR, ['Torque_X', 'Torque_Y', 'Torque_Z'])
BR_Torque_Magnitude = calculate_magnitude(BR, ['Torque_X', 'Torque_Y', 'Torque_Z'])

# Group timestamps into 1-second intervals
FL_Time_Bin = group_timestamps(FL)
CL_Time_Bin = group_timestamps(CL)
BL_Time_Bin = group_timestamps(BL)
FR_Time_Bin = group_timestamps(FR)
CR_Time_Bin = group_timestamps(CR)
BR_Time_Bin = group_timestamps(BR)

# Calculate average and maximum force magnitude
FL_Averaged_M, FL_Maximum_M = calculate_average_maximum(FL_Force_Magnitude, FL_Time_Bin)
CL_Averaged_M, CL_Maximum_M = calculate_average_maximum(CL_Force_Magnitude, CL_Time_Bin)
BL_Averaged_M, BL_Maximum_M = calculate_average_maximum(BL_Force_Magnitude, BL_Time_Bin)
FR_Averaged_M, FR_Maximum_M = calculate_average_maximum(FR_Force_Magnitude, FR_Time_Bin)
CR_Averaged_M, CR_Maximum_M = calculate_average_maximum(CR_Force_Magnitude, CR_Time_Bin)
BR_Averaged_M, BR_Maximum_M = calculate_average_maximum(BR_Force_Magnitude, BR_Time_Bin)

# Calculate average and maximum torque magnitude
FL_Averaged_T, FL_Maximum_T = calculate_average_maximum(FL_Torque_Magnitude, FL_Time_Bin)
CL_Averaged_T, CL_Maximum_T = calculate_average_maximum(CL_Torque_Magnitude, CL_Time_Bin)
BL_Averaged_T, BL_Maximum_T = calculate_average_maximum(BL_Torque_Magnitude, BL_Time_Bin)
FR_Averaged_T, FR_Maximum_T = calculate_average_maximum(FR_Torque_Magnitude, FR_Time_Bin)
CR_Averaged_T, CR_Maximum_T = calculate_average_maximum(CR_Torque_Magnitude, CR_Time_Bin)
BR_Averaged_T, BR_Maximum_T = calculate_average_maximum(BR_Torque_Magnitude, BR_Time_Bin)       

# Plotting average and maximum force and torque magnitudes for each wheel
plot_average_maximum(FL_Averaged_M, FL_Maximum_M, FL_Averaged_T, FL_Maximum_T,
                      'Front Left Wheel Average and Maximum Force Magnitude', 'Force (N)', 
                        'Front Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
plot_average_maximum(CL_Averaged_M, CL_Maximum_M, CL_Averaged_T, CL_Maximum_T,
                      'Center Left Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Center Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
plot_average_maximum(BL_Averaged_M, BL_Maximum_M, BL_Averaged_T, BL_Maximum_T,
                      'Back Left Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Back Left Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
plot_average_maximum(FR_Averaged_M, FR_Maximum_M, FR_Averaged_T, FR_Maximum_T,
                      'Front Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Front Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
plot_average_maximum(CR_Averaged_M, CR_Maximum_M, CR_Averaged_T, CR_Maximum_T,
                      'Center Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Center Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')
plot_average_maximum(BR_Averaged_M, BR_Maximum_M, BR_Averaged_T, BR_Maximum_T,
                      'Back Right Wheel Average and Maximum Force Magnitude', 'Force (N)',
                        'Back Right Wheel Average and Maximum Torque Magnitude','Torque (N·m)')

plt.show()

# Calculate statistics for each wheel's force and torque magnitudes
FL_Stats = calculate_statistics(FL_Force_Magnitude, FL_Torque_Magnitude)
CL_Stats = calculate_statistics(CL_Force_Magnitude, CL_Torque_Magnitude)
BL_Stats = calculate_statistics(BL_Force_Magnitude, BL_Torque_Magnitude)
FR_Stats = calculate_statistics(FR_Force_Magnitude, FR_Torque_Magnitude)
CR_Stats = calculate_statistics(CR_Force_Magnitude, CR_Torque_Magnitude)
BR_Stats = calculate_statistics(BR_Force_Magnitude, BR_Torque_Magnitude)

# Create a DataFrame to display the statistics for all wheels
Stats_Table = pd.DataFrame(
    [FL_Stats, CL_Stats, BL_Stats, FR_Stats, CR_Stats, BR_Stats],
    index=['Front Left', 'Center Left', 'Back Left', 'Front Right', 'Center Right', 'Back Right']
)

print(Stats_Table)

