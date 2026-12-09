import pandas as pd
import numpy as np
import scipy.stats as stats
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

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

# Obtain the pitch angle (Angle_Y) measurements from the IMU data
def calculate_angle(df, column, degrees=False):

    angle = df[column]

    return np.degrees(angle) if degrees else angle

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

# Plotting function for average and maximum magnitudes with pitch angle
def plot_average_maximum_with_pitch(averaged, maximum, pitch, title, ylabel1, ylabel2):

    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Plot average and maximum magnitudes
    ax1.plot(averaged.index, averaged.values, label='Average Y-Axis Torque', linewidth=1.5)
    ax1.plot(maximum.index, maximum.values, label='Maximum Torque', linewidth=.8, linestyle='--', alpha=0.5)

    # Add horizontal line for mean value of averaged
    mean_value = averaged.mean()
    ax1.axhline(mean_value, color='green', linestyle=':', label=f'Mean: {mean_value:.2f}')

    ax1.set_title(title)
    ax1.set_ylabel(ylabel1)
    ax1.set_xlabel('Time (s)')
    ax1.grid(True)

    # Create a second y-axis for pitch angle
    ax2 = ax1.twinx()
    ax2.plot(pitch.index, pitch.values, color='red', label='Pitch Angle', linewidth=1.5)
    ax2.set_ylabel(ylabel2)
        
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax2.legend(lines1 + lines2, labels1 + labels2, loc='upper right')

    plt.tight_layout()

# Create scatter plot of torque vs. pitch angle
def plot_torque_vs_pitch(wheels, Pitch_Averaged):
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), sharex=True, sharey=True)

    for ax, (name, df) in zip(axes.flat, wheels.items()):
        sign = -1 if 'Right' in name else 1 # this is to account for the fact that the right wheels have opposite torque direction compared to the left wheels, per dataset documentation
        Torque_Averaged = (sign * df['Torque_Y']).groupby(group_timestamps(df)).mean()  # Average Torque_Y for each time bin
        data = pd.concat([Pitch_Averaged, Torque_Averaged], axis=1, keys=['pitch', 'torque']).dropna() # Keep only time bins that have both pitch and torque

        slope, intercept = np.polyfit(data['pitch'], data['torque'], deg=1)
        r, p = stats.pearsonr(data['pitch'], data['torque'])
        print(f"{name}: slope={slope:.4f} N·m/deg, intercept={intercept:.4f}, r={r:.3f}")

        x = np.array([data['pitch'].min(), data['pitch'].max()])
        ax.scatter(data['pitch'], data['torque'], alpha=0.5)
        ax.plot(x, slope * x + intercept, color='black')
        ax.set_title(f"{name} (r = {r:.3f})")
        ax.grid(True)

    fig.suptitle('Y-Axis Torque vs. Pitch (1 s averages)')
    fig.supxlabel('Pitch (degrees)')
    fig.supylabel('Torque Y (N·m)')
    fig.tight_layout()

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

# Find local maximums in the magnitude data that exceed a specified threshold
def find_local_maximums(data, magnitude, threshold):

    # Find local maximums
    peaks, properties = find_peaks(magnitude)

    # Keep only peaks exceeding threshold
    peaks = peaks[magnitude.iloc[peaks].values > threshold]

    # Create DataFrame of identified peaks
    Peak_Data = pd.DataFrame({
        'Timestamp': data['Timestamp'].iloc[peaks].values,
        'Magnitude': magnitude.iloc[peaks].values
    })

    return Peak_Data

# Plot the rover's trajectory with identified force and torque peaks
def plot_rover_peaks(GNSS, Force_Peaks, Torque_Peaks, wheel, Force_Threshold, Torque_Threshold):

    GNSS_Plot = GNSS.copy()

    GNSS_Plot['Easting'] = GNSS_Plot['UTM_Easting'] - GNSS_Plot['UTM_Easting'].iloc[0]
    GNSS_Plot['Northing'] = GNSS_Plot['UTM_Northing'] - GNSS_Plot['UTM_Northing'].iloc[0]

    GNSS_Plot = GNSS_Plot.sort_values('Timestamp')

    # Filter peaks for the selected wheel
    Force_Wheel = Force_Peaks[Force_Peaks['Wheel'] == wheel].sort_values('Timestamp')
    Torque_Wheel = Torque_Peaks[Torque_Peaks['Wheel'] == wheel].sort_values('Timestamp')

    # Match peaks to GNSS coordinates
    Force_Locations = pd.merge_asof(Force_Wheel, GNSS_Plot, on='Timestamp', direction='nearest')
    Torque_Locations = pd.merge_asof(Torque_Wheel, GNSS_Plot, on='Timestamp', direction='nearest')

    # Create figure
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

    # Force trajectory
    ax1.plot(GNSS_Plot['Easting'], GNSS_Plot['Northing'], color='gray', alpha=0.6)
    ax1.scatter(Force_Locations['Easting'], Force_Locations['Northing'],
                color='red', s=35, label='Local Maximums')

    # Torque trajectory
    ax2.plot(GNSS_Plot['Easting'], GNSS_Plot['Northing'], color='gray', alpha=0.6)
    ax2.scatter(Torque_Locations['Easting'], Torque_Locations['Northing'],
                color='blue', s=35, label='Local Maximums')

    # Formatting
    ax1.set_title(f'{wheel} Force Peaks > {Force_Threshold} N')
    ax2.set_title(f'{wheel} Torque Peaks > {Torque_Threshold} Nm')

    for ax in (ax1, ax2):
        ax.set_xlabel('East-West Distance (m)')
        ax.set_ylabel('North-South Distance (m)')
        ax.axis('equal')
        ax.grid(True)
        ax.legend()

    plt.tight_layout()