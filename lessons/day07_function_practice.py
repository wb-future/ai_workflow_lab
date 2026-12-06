def check_joint(angle):
    return 0 <= angle <= 180

def mean_angles(angles):
    count = len(angles)
    if count == 0:
        return None
    total = sum(angles)
    return total / count

def adjust_angle(angle, offset = 0):
    return angle + offset

def add_angle_safe(angle, angles = None):
    if angles is None:
        angles = []
    angles.append(angle)
    return angles
