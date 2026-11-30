import numpy as np

# curr = np.array([10.8, -3.8, 5.0])
# targ = np.array([11.2, -4.5, 4.8])
# delta_r = targ - curr
# distance = float(np.linalg.norm(delta_r))
# unit_dir = delta_r / distance

# print(f"Unit Direction: {unit_dir}")

# Example

cps = np.array([
    [10.8, -3.8, 5.0],
    [11.2, -4.5, 4.8],
    [10.1, -4.0, 5.2],
    [11.5, -3.5, 4.5]
])

robot_pos = np.array([10.0, -4.0, 5.0])

delta_r = cps - robot_pos
distance = float(np.linalg.norm(delta_r))
closes_idx = np.argmin(distance)

print(f"Closest checkpoint: {closes_idx}")
print(f"Distance to target: {distance:.3f} m")