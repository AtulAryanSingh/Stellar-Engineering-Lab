import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.lines import Line2D # for custom legend

# 1. Simplified Differential Rotation Math (using previous solar constants)
def differential_rotation(theta_rad, time_days, A=14.713, B=-2.396, C=-1.787):
    """Calculates the amount of stretch (relative lag, in degrees) over time."""
    sin_theta = np.sin(theta_rad)
    omega = A + B * (sin_theta**2) + C * (sin_theta**4) # degree/day at latitude
    equator_speed = A # simplified equator speed as A (poles are different, stretch is relative)
    delta_phi_deg = (equator_speed - omega) * time_days # stretch relative to equator
    return delta_phi_deg # stretch in degrees (relative lag)

# 2. Setup 3D Plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_title("Magnetic Rubber Bands Stretching Visualization")
ax.set_xlabel("X (Solar Radii - simplified)")
ax.set_ylabel("Y (Solar Radii - simplified)")
ax.set_zlabel("Z (Solar Radii - simplified)")
ax.set_box_aspect([1, 1, 1]) # ensure equal aspect ratio for better visualization

# 3. Define initial field lines parameters
num_lines = 10
max_theta_deg = 80 # lines extend near poles
line_resolutions = 100
r = 1 # Simplified solar radii for surface plot

# 4. Define initial line phi positions
phi_start_deg = np.linspace(0, 360, num_lines, endpoint=False)

# Plot Initial lines faintly
for phi_s in phi_start_deg:
    theta_line_deg = np.linspace(-max_theta_deg, max_theta_deg, line_resolutions)
    theta_line_rad = np.radians(theta_line_deg)

    # Plot Initial Line (before stretch)
    x_start = r * np.cos(np.radians(theta_line_deg)) * np.cos(np.radians(phi_s))
    y_start = r * np.cos(np.radians(theta_line_deg)) * np.sin(np.radians(phi_s))
    z_start = r * np.sin(np.radians(theta_line_deg))
    ax.plot(x_start, y_start, z_start, color='cyan', alpha=0.3, label='_nolegend_') # faintly plot initial lines

# 5. Simulate Stretching (over different time snapshots)
time_points = [5, 15, 30] # different time points (days) for snapshots
# colormap plasma is good for visualization of time progression
stretch_colors = plt.cm.plasma(np.linspace(0.2, 0.8, len(time_points)))

for i, t in enumerate(time_points):
    line_color = stretch_colors[i]
    for phi_s in phi_start_deg:
        theta_line_deg = np.linspace(-max_theta_deg, max_theta_deg, line_resolutions)
        theta_line_rad = np.radians(theta_line_deg)

        # Calculate stretch for each point on the line
        stretch_deg = differential_rotation(theta_line_rad, t) # relative lag
        phi_stretched_deg = phi_s - stretch_deg # simplified lag calculation: poles lag behind

        # Stretched Line Coordinates
        x_stretched = r * np.cos(np.radians(theta_line_deg)) * np.cos(np.radians(phi_stretched_deg))
        y_stretched = r * np.cos(np.radians(theta_line_deg)) * np.sin(np.radians(phi_stretched_deg))
        z_stretched = r * np.sin(np.radians(theta_line_deg))

        # Plot Stretched Line
        ax.plot(x_stretched, y_stretched, z_stretched, color=line_color, alpha=0.7, label='_nolegend_')

# Add custom legend to explain the colored snapshots
custom_lines = [Line2D([0], [0], color='cyan', alpha=0.3, lw=2),
                Line2D([0], [0], color=stretch_colors[0], alpha=0.7, lw=2),
                Line2D([0], [0], color=stretch_colors[1], alpha=0.7, lw=2),
                Line2D([0], [0], color=stretch_colors[2], alpha=0.7, lw=2)]
ax.legend(custom_lines, ['Initial (Day 0)', f'Stretched (Day {time_points[0]})', f'Stretched (Day {time_points[1]})', f'Stretched (Day {time_points[2]})'])

# 6. Show the Plot
plt.show()
