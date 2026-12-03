import math


def smooth_arc(cx, cy, rx, ry, a0, a1):
    pieces = max(1, math.ceil(abs(a1 - a0) / 90))
    step = (a1 - a0) / pieces
    k = 4 / 3 * math.tan(math.radians(step) / 4)
    segments = []
    for index in range(pieces):
        t0 = math.radians(a0 + index * step)
        t1 = math.radians(a0 + (index + 1) * step)
        p0 = (cx + rx * math.cos(t0), cy + ry * math.sin(t0))
        p3 = (cx + rx * math.cos(t1), cy + ry * math.sin(t1))
        p1 = (p0[0] - k * rx * math.sin(t0), p0[1] + k * ry * math.cos(t0))
        p2 = (p3[0] + k * rx * math.sin(t1), p3[1] - k * ry * math.cos(t1))
        segments.append(("C", p1, p2, p3))
    return segments
