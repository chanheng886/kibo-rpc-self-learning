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

yaw = 90
pitch = -45
tasks2a = eula_to_quaternion(0,0, np.radians(yaw))
tasks2b = eula_to_quaternion(0, np.radians(pitch), 0)
print(f"Tasks A: {tasks2a}\n")
print(f"Tasks B: {tasks2b}")