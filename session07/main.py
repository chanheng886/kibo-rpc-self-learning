import numpy as np

def eula_to_quaternion(roll, pitch, yaw):
    cos_roll, sin_roll = np.cos(roll * 0.5), np.sin(roll * 0.5)
    cos_pitch, sin_pitch = np.cos(pitch * 0.5), np.sin(pitch * 0.5)
    cos_yaw, sin_yaw = np.cos(yaw * 0.5), np.sin(yaw * 0.5)

    qw = cos_roll * cos_pitch * cos_yaw + sin_roll * sin_pitch * sin_yaw
    qx = sin_roll * cos_pitch * cos_yaw - cos_roll * sin_pitch * sin_yaw
    qy = cos_roll * sin_pitch * cos_yaw + sin_roll * cos_pitch * sin_yaw
    qz = cos_roll * cos_pitch * sin_yaw - sin_roll * sin_pitch * cos_yaw

    return [f"{float(val) + 0.0:.4f}" for val in (qx, qy, qz, qw)]

def validate_quaternion(q, tolerance = 1e-6):
    qw, qx, qy, qz = q
    norm_sq = qw**2 + qx**2 + qy**2 + qz**2
    assert(
        abs(norm_sq - 1.0) < tolerance), f"Quaternion nrom validation failed Got ||q|| = {norm_sq:.8f}"
    return True

def eular_distance(current_pos, target_pos):
    curr = np.array(current_pos, dtype=float)
    targ = np.array(target_pos, dtype=float)
    delta_r = targ - curr 
    dis = float(np.linalg.norm(delta_r))
    return delta_r, dis

yaw = 90
pitch = -45
tasks2a = eula_to_quaternion(0,0, np.radians(yaw))
tasks2b = eula_to_quaternion(0, np.radians(pitch), 0)
print(f"Tasks A: {tasks2a}\n")
print(f"Tasks B: {tasks2b}")

current_position, target_position = [10.5, -4.2, 5.1], [11.2, -3.8, 4.6]
delta_r, dis = eular_distance(current_position, target_position)
print(f"Delta R: {delta_r}\n")
print(f"Distance: {dis:.4} m")


angles = eula_to_quaternion(np.radians(0), np.radians(-30), np.radians(45))
print(f"Compound Pitch & Yaw: {angles}")

waypoint1 = [10.2, -4.0, 4.8]
waypoint2 = [11.4, -3.5, 5.3]
delta_r, dis = eular_distance(waypoint1, waypoint2)
print(f"Delta R: {delta_r}\n")
print(f"Distance: {dis:.3f}m")
