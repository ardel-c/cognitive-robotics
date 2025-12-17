import numpy as np
import matplotlib.pyplot as plt

# Initial position and orientation
x_0, y_0, theta_0 = 3, 2, -30  # Initial pose in meters and degrees

# Define the eight pose estimates with varying noise in each movement component
poses = [
    {"delta_rot1": 30, "delta_trans": 10.5, "delta_rot2": 15},
    {"delta_rot1": 30, "delta_trans": 10.5, "delta_rot2": 5},
    {"delta_rot1": 30, "delta_trans": 9.5, "delta_rot2": 15},
    {"delta_rot1": 30, "delta_trans": 9.5, "delta_rot2": 5},
    {"delta_rot1": 10, "delta_trans": 10.5, "delta_rot2": 15},
    {"delta_rot1": 10, "delta_trans": 10.5, "delta_rot2": 5},
    {"delta_rot1": 10, "delta_trans": 9.5, "delta_rot2": 15},
    {"delta_rot1": 10, "delta_trans": 9.5, "delta_rot2": 5}
]

# Function to compute new pose given initial pose and movement parameters
def compute_pose(x, y, theta, delta_rot1, delta_trans, delta_rot2):
    # First rotation
    theta += delta_rot1
    theta_rad = np.radians(theta)
    
    # Translation
    x += delta_trans * np.cos(theta_rad)
    y += delta_trans * np.sin(theta_rad)
    
    # Second rotation
    theta += delta_rot2
    return x, y, theta

# Plotting setup
plt.figure(figsize=(10, 10))
plt.plot(x_0, y_0, 'ko', label='Initial Position')  # Initial position

# Compute and plot each pose with noise
colors = plt.cm.viridis(np.linspace(0, 1, len(poses)))  # Unique colors for each pose
for i, (pose, color) in enumerate(zip(poses, colors), start=1):
    x, y, theta = compute_pose(x_0, y_0, theta_0,
                               pose["delta_rot1"], pose["delta_trans"], pose["delta_rot2"])
    theta_rad = np.radians(theta)  # Final orientation in radians
    
    # Plot line from initial position to final position
    plt.plot([x_0, x], [y_0, y], marker='o', color=color, label=f'Pose {i}')
    print(i, "x: ", x, "y: ", y, "theta: ", theta, "\n")
    # Add an arrow to indicate orientation
    dx = 0.5 * np.cos(theta_rad)  # Short arrow for direction
    dy = 0.5 * np.sin(theta_rad)
    plt.arrow(x, y, dx, dy, head_width=0.2, head_length=0.2, fc=color, ec=color)

    # Add text label for each pose
    # plt.text(x, y, f'Pose {i}', fontsize=12, ha='right', color=color)

# Finalize plot
plt.xlabel('X position (m)')
plt.ylabel('Y position (m)')
plt.title('Pose Estimates with Noise Variations')
plt.legend()
plt.grid(True)
plt.axis('equal')
plt.savefig("CR.png", format='png', dpi=300)
plt.show()
