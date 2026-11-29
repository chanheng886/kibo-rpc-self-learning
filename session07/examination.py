import numpy as np

def eluar_distance(current_pos, target_pos):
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
    qx = 
    
    return [float(qw), float(qx), float(qy), float(qz)]
