import numpy as np

# Tasks 01
def eular_distance(current_pos, target_pos):
    curr = np.array(current_pos, dtype=float)
    targ = np.array(target_pos, dtype=float)
    delta_r = targ - curr
    dis = float(np.linalg.norm(delta_r))
    return delta_r, dis

def eular_to_quaternion(roll, pitch, yaw):
    cos_roll, sin_roll = np.cos(roll * 0.5), np.sin(roll * 0.5)
    cos_pitch, sin_pitch = np.cos(pitch * 0.5), np.sin(pitch * 0.5)
    cos_yaw, sin_yaw = np.cos(yaw * 0.5), np.sin(yaw * 0.5)

    qw = cos_roll * cos_pitch * cos_yaw + sin_roll * sin_pitch * sin_yaw
    qx = sin_roll * cos_pitch * cos_yaw - cos_roll * sin_pitch * sin_yaw
    qy = cos_roll * sin_pitch * cos_yaw + sin_roll * cos_pitch * sin_yaw
    qz = cos_roll * cos_pitch * sin_yaw - sin_roll * sin_pitch * cos_yaw
    
    return [f"{float(val) + 0.0:.4f}" for val in (float(qx), float(qy), float(qz), float(qw))]

# Tasks 2A:
yaw = 90 
yaw = eular_to_quaternion(0, 0, np.radians(yaw))

# Tasks 2B
pitch = -45
pitch = eular_to_quaternion(0, np.radians(pitch), 0)
print(f"Yaw: {yaw}")
print(f"Pitch: {pitch}")

# Tasks 3

def validate_quaternion(q, tolerance = 1e-6):
    qw, qx, qy, qz = q
    norm_sq = qw**2 + qx**2 + qy**2 + qz**2
    assert(abs(norm_sq-1.0) < tolerance), f"Quaternion norm validation failed Got ||q|| = {norm_sq:.8f}"

# Tasks 4
checkpoint_a = [10.5, -4.2, 5.1]
checkpoint_b = [11.2, -3.8, 4.6]
delta_r, distance = eular_distance(checkpoint_a, checkpoint_b)
print(f"Delta R: {delta_r} m")
print(f"Distance: {distance:.4f} m")

# Compound Pitch & Yaw

roll = 0
pitch = -30 
yaw = 45
angles_1 = eular_to_quaternion(np.radians(roll), np.radians(pitch), np.radians(yaw))
print(f"Angles: {angles_1}")

# Velocity & Travel Time
waypoint_1 = [10.2, -4.0, 4.8]
waypoint_2 = [11.4, -3.5, 5.3]

displacement, distance = eular_distance(waypoint_1, waypoint_2)
v_speed = 0.15
time = distance / v_speed
print(f"Displacement: {displacement} m")
print(f"Distance: {distance:.3f} m")
print(f"Minimum flight duration: {time:.2} s")

# Attitude Reversal Check
yaw_01 = 180
yaw_02 = -180

yaw_01 = eular_to_quaternion(0, 0, np.radians(yaw_01))
yaw_02 = eular_to_quaternion(0, 0, np.radians(yaw_02))
print(f"Yaw: {yaw_01}")
print(f"Yaw: {yaw_02}")

# Check Time 01
def coordinate_system_check(x, y, z):
    in_x = 9.5 <= x <= 12.0
    in_y = -4.5 <= y <= -3.5
    in_z = 4.2 <= z <= 5.8
    valid = in_x and in_y and in_z
    status = "PASS" if valid else "FAIL"
    print(f"[{status} Pos = ({x:.2f}, {y:.2f}, {z:.2f})] | f")
    return valid