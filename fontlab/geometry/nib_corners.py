import math


def nib_corners(x, y, length, thickness, angle):
    radians = math.radians(angle)
    ax, ay = math.cos(radians) * length / 2, math.sin(radians) * length / 2
    bx, by = -math.sin(radians) * thickness / 2, math.cos(radians) * thickness / 2
    return [(x + ax + bx, y + ay + by), (x - ax + bx, y - ay + by), (x - ax - bx, y - ay - by), (x + ax - bx, y + ay - by)]
