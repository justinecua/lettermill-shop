import math

from constants.metrics import FACET_POLYGON


def facet_hit(degrees):
    dx, dy = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    best = None
    for index, (ax, ay) in enumerate(FACET_POLYGON):
        bx, by = FACET_POLYGON[(index + 1) % len(FACET_POLYGON)]
        ex, ey = bx - ax, by - ay
        denominator = dx * ey - dy * ex
        if abs(denominator) < 1e-9:
            continue
        t = (ax * ey - ay * ex) / denominator
        u = (ax * dy - ay * dx) / denominator
        if t > 0 and -1e-9 <= u <= 1 + 1e-9 and (best is None or t < best):
            best = t
    return dx * best, dy * best
