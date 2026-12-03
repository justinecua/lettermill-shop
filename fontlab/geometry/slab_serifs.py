import math

from .circle import circle
from .flatten import flatten
from .points_along import points_along
from .polygon import polygon

SHORTEST = 2.8
SHORT_UNITS = 380
TOUCH = 30


def slab_serifs(glyph, transform, contours, size_x, size_y, reach, thickness, ball):
    if glyph.get("uniform"):
        return []
    weight = 2 * max(size_x, size_y)
    flats = [flatten(contour) for contour in contours]
    shortest = max(weight * SHORTEST, math.dist(transform(0, 0), transform(SHORT_UNITS, 0)))
    touch = max(weight * 0.75, TOUCH)

    shapes = []
    for index, (contour, points) in enumerate(zip(contours, flats)):
        travel = sum(math.dist(a, b) for a, b in zip(points, points[1:]))
        if contour["closed"] or travel < shortest:
            continue
        others = [point for other, flat in enumerate(flats) if other != index for point in points_along(flat, 8, False)]
        ends = [
            (points[0], points[1], contour["segments"][0][0]),
            (points[-1], points[-2], contour["segments"][-1][0]),
        ]
        for (x, y), (nx, ny), kind in ends:
            if any(math.dist((x, y), point) < touch for point in others):
                continue
            length = math.dist((x, y), (nx, ny)) or 1
            dx, dy = (x - nx) / length, (y - ny) / length
            if kind == "C":
                shapes.append(circle(x - dx * weight * 0.1, y - dy * weight * 0.1, ball))
                continue
            if abs(dy) >= abs(dx):
                edge = y + math.copysign(size_y, dy)
                inner = edge - math.copysign(thickness, dy)
                half = size_x / abs(dy) + reach
                shapes.append(polygon([(x - half, inner), (x + half, inner), (x + half, edge), (x - half, edge)]))
            else:
                edge = x + math.copysign(size_x, dx)
                inner = edge - math.copysign(thickness, dx)
                half = size_y / abs(dx) + reach
                shapes.append(polygon([(inner, y - half), (edge, y - half), (edge, y + half), (inner, y + half)]))
    return shapes
