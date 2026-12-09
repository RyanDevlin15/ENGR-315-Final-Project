# Final Project

**Project Title:** Wheel Force & Torque Analysis with IMU & GPS Data for a Planetary Rover

**Team Name:** Founding Frontier

**Team Members:** Ryan Devlin, Andrew Koeppel, Nolan Tift

# Project Organization

This file is broken up into four folders: Data, Extra Files, Figures, and Questions.

**Data:** This folder holds all the csv files that we used in our project. The first six files are the corrected force & torque data for each wheel. The seventh file is the GNSS data which holds the satellite information we used to plot the trajectory of the rover. The eight file is the IMU data.

**Extra Files:** This folder holds the Function.py file. This file contains any functions used across multiple files and large functions used multiple times within a file to minimize the amount of lines of code within each Question file.

**Figures:** This folder holds three subfolders, one for each question. Each subfolder holds whatever figures generated from code of their respective question.

**Questions:** This folder holds the files for each question. There are three folders and each one has the code used to perform the analysis for it's respective question. Some of these files draw functions from the Function.py file so that the code within each Question file isn't too long.

# Objective and Motivation
Our team chose to investigate planetary rover loading and motion because of our interests in robotics and mechanical engineering. Two members of our team are also involved in the NASA rover Lunabotics capstone and wanted to pursue a project related to their capstone work. Analyzing force, torque, IMU, and GPS data from a planetary rover provides an opportunity to apply computational methods to a real-world engineering application while exploring questions relevant to rover design and operation.

The objective of this project is to analyze force and torque measurements collected from a rover's six wheels, along with IMU and GPS data recorded during a traverse. By examining how mechanical loading changes over time, comparing force variability across wheel measurement axes, and investigating the relationship between rover pitch and wheel torque, we aim to better understand the mechanical demands experienced during operation. The findings may provide useful insight into rover behavior and help identify areas for further investigation in the design and testing of the Lunabotics capstone rover.

## Selected Dataset

**Dataset:** BASEPROD: The Bardenas Semi-Desert Planetary Rover Dataset

**Dataset Paper:** https://pmc.ncbi.nlm.nih.gov/articles/PMC11437203/

**Dataset Download:** https://roboshare.esa.int/index.php/s/mzUOLbZI83jrZNO/download

Our team selected approximately 20 minutes of data from a single rover traverse. The dataset includes the rover's path, timestamped force and torque measurements from all six wheels, and IMU data from the rover chassis. Both raw and corrected sensor readings are available, and we plan to use the corrected readings for our analysis.

## Selected Research Questions

**Question 1:** How do force and torque magnitudes vary over time as the rover traverses the course?

We expect force and torque magnitudes to fluctuate throughout the traverse, with some periods experiencing higher mechanical loads than others. Identifying these periods may help determine operating conditions that warrant further investigation during rover design and testing.

**Question 2:** How does force variability compare across each wheel's three measurement axes?

We expect force variability to differ between measurement axes and wheels. Comparing these differences may help identify directions and wheel assemblies that experience greater fluctuations in loading, providing information relevant to the structural design of rover components.

**Question 3:** How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?

We expect Y-axis torque to vary with the rover's pitch angle, potentially showing different relationships between the front and rear wheels. Identifying these relationships, or determining that they are weak, may help inform future drivetrain testing for the Lunabotics rover.

# Introduction/Context of Project

The BASEPROD dataset was collected during field tests of MaRTA, a half-scale model of the six-wheeled ExoMars Rosalind Franklin rover, in the Bardenas Reales semi-desert in Spain in July 2023. The rover traversed varied terrain, including dried riverbeds, slopes, pebbles, and rock outcrops. Six force-torque sensors mounted at the wheel assemblies recorded mechanical loading, while an onboard IMU recorded the rover chassis's orientation, angular velocity, and linear acceleration.

These measurements provide an opportunity to investigate how wheel loading varies during a traverse and how it relates to rover motion. This project focuses on one approximately 20-minute traverse and uses the corrected force-torque measurements alongside the IMU data. The analysis will use Python to process the sensor measurements, calculate relevant metrics, and investigate patterns related to wheel loading, force variability, and the relationship between rover pitch and wheel torque.

# Implementation Details

## Question 1: How do force and torque magnitudes vary over time as the rover traverses the course?

**Method:** The corrected force and torque measurements from all six wheel assemblies will be processed using their X, Y, and Z components. The resultant force and torque magnitudes will be calculated for each wheel at each timestamp. The measurements will then be plotted against elapsed time to examine how mechanical loading changes throughout the traverse.

**Metrics:** The primary metrics will be resultant force magnitude (N) and resultant torque magnitude (N·m). Maximum, minimum, mean, and standard deviation values will also be calculated to summarize the loading experienced by each wheel.

**Tools:** Python will be used with pandas to read and organize the data, NumPy to calculate resultant magnitudes and summary statistics, and Matplotlib to generate time-series plots.

**Planned Visualizations:** Time-series plots will show resultant force and torque magnitudes versus elapsed time. Separate plots will be used for force and torque because they have different units. These plots will help identify periods of increased loading and compare loading patterns across the six wheels.

## Question 2: How does force variability compare across each wheel's three measurement axes?

**Method:** The corrected X, Y, and Z force measurements will be analyzed separately for each of the six wheels. Statistical measures will be calculated for each component and compared across wheels and measurement axes to identify differences in force variability.

**Metrics:** The mean and standard deviation of each force component will be calculated. The standard deviation will be used as the primary measure of variability, with larger values indicating greater fluctuations in the measured force component.

**Tools:** pandas and NumPy will be used to organize the measurements and calculate statistical summaries. Matplotlib will be used to visualize and compare the results.

**Planned Visualizations:** A grouped bar chart will compare the standard deviation of the X, Y, and Z force components across all six wheels. This visualization will help identify which measurement axes and wheel assemblies experience the greatest force variability.

## Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?

**Method:** The rover's pitch angle will be obtained from the IMU's `Angle_Y` measurements. These values will be aligned by timestamp with the corrected `Torque_Y` measurements from the front-left, front-right, back-left, and back-right wheels. Time series plots and linear regression will be used to investigate the relationship between pitch angle and Y-axis torque for the front and rear wheels.

**Metrics:** The primary metrics will be pitch angle, Y-axis torque, the correlation coefficient, and the slope of the fitted regression line. These values will help characterize the strength, direction, and approximate linear trend of the relationship.

**Tools:** pandas will be used to align the timestamped measurements, NumPy will support data processing, Matplotlib will generate time series plots, and SciPy will be used to calculate correlation and linear regression statistics.

**Planned Visualizations:** Scatter plots will display pitch angle against Y-axis torque, with fitted regression lines to show the overall trends. Front and rear wheel measurements will be compared to determine whether their torque relationships with pitch differ. A weak relationship would suggest that pitch alone does not explain the observed torque variation.

# Results

## Question 1: How do force and torque magnitudes vary over time as the rover traverses the course?

### Wheel Average & Maximum Force & Torque Magnitude Graphs

![Front Left Wheel](Figures/Question1/FL_Force_Torque.png)
**Figure 1:** Average and maximum resultant force and torque magnitudes over time for the front-left wheel.

![Center Left Wheel](Figures/Question1/CL_Force_Torque.png)
**Figure 2:** Average and maximum resultant force and torque magnitudes over time for the center-left wheel.

![Back Left Wheel](Figures/Question1/BL_Force_Torque.png)
**Figure 3:** Average and maximum resultant force and torque magnitudes over time for the back-left wheel.

![Front Right Wheel](Figures/Question1/FR_Force_Torque.png)
**Figure 4:** Average and maximum resultant force and torque magnitudes over time for the front-right wheel.

![Center Right Wheel](Figures/Question1/CR_Force_Torque.png)
**Figure 5:** Average and maximum resultant force and torque magnitudes over time for the center-right wheel.

![Back Right Wheel](Figures/Question1/BR_Force_Torque.png)
**Figure 6:** Average and maximum resultant force and torque magnitudes over time for the back-right wheel.

### Statistical Analysis on Wheels

**Table 1:** Summary statistics of resultant force and torque magnitudes for all six rover wheels, including mean, standard deviation, maximum, minimum, and median values.
| Wheel | Mean Force (N) | Max Force (N) | Mean Torque (N·m) | Max Torque (N·m) |
|:---:|:---:|:---:|:---:|:---:|
| Front Left | 19.126 | 105.712 | 2.100 | 13.739 |
| Center Left | 25.541 | 93.281 | 3.262 | 11.756 |
| Back Left | 22.895 | 72.776 | 2.714 | 10.302 |
| Front Right | 14.255 | 96.398 | 1.937 | 15.806 |
| Center Right | 21.943 | 87.555 | 2.591 | 12.501 |
| Back Right | 13.835 | 74.694 | 1.768 | 9.496 |

### Rover Trajectory with GPS, Timestamp, & Altitude Markers

![Rover Course](Figures/Rover_Course.png)
**Figure 7:** Rover trajectory with GPS tags overlaid on aerial map. [2]

![Rover Trajectory with Timestamp Markers](Figures/Question1/Rover_Trajectory_Altitude.png)
**Figure 8:** Rover trajectory showing its approximate position at 200-second intervals throughout the traverse and 20 altitude markers.

### Rover Trajectory with Force and Torque Markers per Wheel

![Front Left Wheel Peak Locations](Figures/Question1/FL_Trajectory_Peaks.png)
**Figure 9:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the front-left wheel.

![Center Left Wheel Peak Locations](Figures/Question1/CL_Trajectory_Peaks.png)
**Figure 10:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the center-left wheel.

![Back Left Wheel Peak Locations](Figures/Question1/BL_Trajectory_Peaks.png)
**Figure 11:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the back-left wheel.

![Front Right Wheel Peak Locations](Figures/Question1/FR_Trajectory_Peaks.png)
**Figure 12:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the front-right wheel.

![Center Right Wheel Peak Locations](Figures/Question1/CR_Trajectory_Peaks.png)
**Figure 13:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the center-right wheel.

![Back Right Wheel Peak Locations](Figures/Question1/BR_Trajectory_Peaks.png)
**Figure 14:** Locations of local force maxima exceeding 50 N and torque maxima exceeding 7 N·m for the back-right wheel.

## Question 2: How does force variability compare across each wheel's three measurement axes?

**Table 2:** Mean force about each wheel’s measurement axes.

| Wheel | Mean X-axis force (N) | Mean Y-axis force (N) | Mean Z-axis force (N) |
|---|---:|---:|---:|
| Front Left (FL) | -6.515 | -4.091 | 11.215 |
| Center Left (CL) | -8.367 | -20.980 | -3.695 |
| Back Left (BL) | 17.626 | 10.647 | 1.958 |
| Front Right (FR) | -0.246 | -2.103 | -1.488 |
| Center Right (CR) | -4.080 | -16.520 | -4.724 |
| Back Right (BR) | 2.484 | 6.423 | 3.854 |

The force variability for the front and center wheels (both left and right) was greatest in the Z axis, followed by X and then Z. Both the back wheels experienced the greatest for variability in the X axis, followed by Y and then Z. The front left wheel recorded the highest standard deviations in the X and Z axis of 10.537 N and 11.164 N. The back right wheel recorded the highest Y axis standard deviation or 8.452 N.

**Table 3:** Sample standard deviation of force about each wheel’s measurement axes.

| Wheel | X-axis standard deviation (N) | Y-axis standard deviation (N) | Z-axis standard deviation (N) |
|---|---:|---:|---:|
| Front Left (FL) | 10.537 | 7.996 | 11.164 |
| Center Left (CL) | 7.716 | 7.466 | 9.550 |
| Back Left (BL) | 8.820 | 7.646 | 5.877 |
| Front Right (FR) | 9.828 | 8.051 | 10.413 |
| Center Right (CR) | 8.327 | 6.667 | 10.192 |
| Back Right (BR) | 9.113 | 8.452 | 5.532 |

![Center Right Wheel Peak Locations](Figures/Question2/force_variability.png)

**Figure 15:** Force variability across the six wheels

## Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?

### Average and Maximum Y-Axis Torque vs. Pitch Angle Graphs

![Front Left Wheel](Figures/Question3/FL_Torque_Pitch.png)
**Figure 16:** Average and maximum Y-Axis Torque vs. Pitch over time for the front-left wheel.

![Back Left Wheel](Figures/Question3/BL_Torque_Pitch.png)
**Figure 17:** Average and maximum Y-Axis Torque vs. Pitch over time for the back-left wheel.

![Front Right Wheel](Figures/Question3/FR_Torque_Pitch.png)
**Figure 18:** Average and maximum Y-Axis Torque vs. Pitch over time for the front-right wheel.

![Back Right Wheel](Figures/Question3/BR_Torque_Pitch.png)
**Figure 19:** Average and maximum Y-Axis Torque vs. Pitch over time for the back-right wheel.

### Correlation Analysis

**Table 4:** Slope and correlation coefficient of Y-axis torque vs. pitch angle for the front and rear wheels.

| Wheel | Slope | Correlation Coefficient |
|---|---|---|
| Front Left (FL) | 0.2841 N·m/deg | 0.267 |
| Back Left (BL) | -0.1227 N·m/deg | -0.120 |
| Front Right (FR) | -0.2084 N·m/deg | -0.181 |
| Back Right (BR) | 0.0901 N·m/deg | 0.084 |

Linear relationships between pitch angle and 1-second averaged Y-axis torque were weak for all four wheels, with correlation coefficients ranging from -0.181 to 0.267. The front-left wheel showed a weak positive correlation, while the back-left wheel showed a weak negative correlation. The front-right wheel also had a weak negative correlation, and the back-right wheel had a weak positive correlation. These results suggest that pitch angle alone does not strongly explain the observed variations in Y-axis torque for either the front or rear wheels.

# Conclusions

## Question 1: How do force and torque magnitudes vary over time as the rover traverses the course?

The results demonstrate that force and torque loading varied throughout the rover's traverse, with noticeable differences between the six wheels. Overall, the left-side wheels experienced greater loading than the right-side wheels. The left wheels had an average force of 22.52 N and average torque of 2.69 N·m, compared to 16.68 N and 2.10 N·m for the right wheels. Additionally, the left-side wheels experienced more local maxima exceeding the selected force and torque thresholds of 50 N and 7 N·m.

The center wheels experienced the highest average force and torque on their respective sides, while the front wheels experienced the highest maximum force and torque on their respective sides. Specifically, the front-left wheel recorded the highest force magnitude of 105.712 N, while the front-right wheel recorded the highest torque magnitude of 15.806 N·m. These differences demonstrate that average and peak loading varied between individual wheels.

A particularly noticeable trend occurred between approximately 300–400 seconds, when both average and maximum force and torque measurements decreased across all six wheels. This interval coincided with the rover traveling along a relatively straight section of the course that appeared darker in the aerial imagery. One possible explanation is that this section consisted of firmer or more compact terrain, resulting in lower wheel loading. However, without detailed terrain measurements, this relationship cannot be confirmed.

The spatial distribution of local maxima also demonstrated that high-loading events occurred at different locations throughout the traverse. The left-side wheels experienced numerous peaks between 50–300 seconds and again between approximately 550–800 seconds. Additionally, some loading events occurred at similar times across multiple wheels. For example, the center-left and back-left wheels experienced a maximum peak around 450 seconds, while the center-right and back-right wheels experienced a maximum peak around 125 seconds.

Finally, the GNSS altitude measurements showed relatively little elevation change throughout the traverse, decreasing from approximately 399.3 m to 398.3 m. This suggests that substantial elevation changes were unlikely to be the primary explanation for the variations in wheel loading. Instead, differences in terrain characteristics, such as soil firmness, surface texture, and composition, may have contributed to the observed changes in force and torque. However, additional terrain measurements would be necessary to establish these relationships.

Overall, the analysis demonstrates that rover wheel loading varied both spatially and temporally throughout the traverse. Differences between the left and right sides, variations between front, center, and rear wheels, and changes in loading along the course highlight the importance of evaluating individual wheel measurements when analyzing rover-terrain interactions.

## Question 2: How does force variability compare across each wheel's three measurement axes?

The results show that force variability differed across each measurement axis and the greatest variability was dependent on the wheel position. For the front and center wheels, the Z axis experienced the greatest variability on both sides of the rover. While the back wheels experienced the greatest variability in the X axis. Both sides of the rover experiencing the same pattern demonstrates that the variability was consistent across wheel positions during the traverse. 

The mean measurements showcase how average force does not adequately account for changing wheel loads. For instance, the front right wheel had a mean X axis force of -0.246 N but a standard deviation of 9.828 N, showing that a signed average close to zero is not indicative of small force variation.

Force variability along each axis indicates different loading directions that should be considered in the wheel design. Forces in the longitudinal direction (forward/backwards) are relevant to the transfer of loads caused by ground resistance through the tread, spokes, and hub. Forces along the lateral direction (left/right) help evaluate sideways bending and ensure that attachments are secure. Vertical forces (up/down) are useful for evaluating radial support through the spokes. The results indicated that vertical fluctuations deserve attention at the front wheels, while longitudinal fluctuations also deserve attention at the rear wheels. 

For the Lunabotics projects, this force variation analysis method could be applied to evaluate the wheel hub, spokes, and tread attachments to identify directions that warrant closer structural analysis and further load testing. Although this alone does not establish the required strength or fatigue life of a component. For that specific information regarding the material properties and specific geometry would need to be known.

## Question 3: How does the rover's pitch angle relate to the measured Y-axis torque at the front and rear wheels?

The results show only a weak linear relationship between rover pitch angle and wheel Y-axis torque. The front wheels had somewhat stronger correlations than the rear wheels, but all four wheels had correlation coefficients between -0.181 and 0.267. The front-left and back-right slopes were positive, while the front-right and back-left slopes were negative. These weak correlations suggest that pitch angle alone does not strongly explain the observed variations in Y-axis torque for either the front or rear wheels. This may reflect differences in sensor orientation, wheel slip, terrain variation, or other factors that influence torque measurements.

These results partially support our expectation: the fitted relationships differed between wheels, but there was no clear front-versus-rear pattern. Pitch alone does not explain most of the observed torque variation. Terrain roughness, wheel slip and speed changes are possible contributors. For Lunabotics rover design, this suggests that Y-axis torque may not be reliably predicted from pitch angle alone. Additional factors should be considered when evaluating wheel loading and drivetrain performance.

# References/Source Files

1. BASEPROD: The Bardenas Semi-Desert Planetary Rover Dataset. Research paper. https://pmc.ncbi.nlm.nih.gov/articles/PMC11437203/

2. BASEPROD: The Bardenas Semi-Desert Planetary Rover Dataset. Dataset download. https://roboshare.esa.int/index.php/s/mzUOLbZI83jrZNO/download