import math


def ellipse_point(cx, cy, rx, ry, degrees):
    angle = math.radians(degrees)
    return cx + rx * math.cos(angle), cy + ry * math.sin(angle)
