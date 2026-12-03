import math

from constants.metrics import FACET_POLYGON

from .facet_hit import facet_hit


def faceted_arc(cx, cy, rx, ry, a0, a1):
    direction = 1 if a1 > a0 else -1
    corners = []
    for ux, uy in FACET_POLYGON:
        base = math.degrees(math.atan2(uy, ux))
        for turn in range(-3, 4):
            angle = base + 360 * turn
            if min(a0, a1) < angle < max(a0, a1):
                corners.append((angle, ux, uy))
    corners.sort(key=lambda corner: corner[0] * direction)
    points = [facet_hit(a0)] + [(ux, uy) for _, ux, uy in corners] + [facet_hit(a1)]
    start = (cx + rx * points[0][0], cy + ry * points[0][1])
    return [("L", (cx + rx * ux, cy + ry * uy)) for ux, uy in points[1:]], start
