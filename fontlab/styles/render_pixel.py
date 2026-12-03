import math

from constants.metrics import ACCENT_FROM
from geometry.flatten import flatten
from geometry.polygon import polygon
from geometry.skeleton_contours import skeleton_contours
from geometry.union_all import union_all


def render_pixel(glyph, transform, settings):
    cell = settings["cell"]
    brush = settings["brush"]
    offset = 0.5 - (brush - 1) / 2

    def mark(x, y, accent):
        column = math.floor(x / cell + offset)
        row = math.floor(y / cell + offset)
        cells.update((column + i, row + j, accent) for i in range(brush) for j in range(brush))

    contours = skeleton_contours(glyph, lambda x, y: (x, y), faceted=False)

    cells = set()
    for contour in contours:
        points = flatten(contour)
        accent = min(y for _, y in points) >= ACCENT_FROM
        for a, b in zip(points, points[1:] or points):
            steps = max(1, int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) / (cell / 4)))
            for index in range(steps + 1):
                t = index / steps
                mark(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, accent)
    for x, y in glyph.get("dots", []):
        mark(x, y, y >= ACCENT_FROM)

    origin = transform(0, 0)
    unit = transform(cell, cell)
    size_x = unit[0] - origin[0]
    size_y = unit[1] - origin[1]
    half_x = (size_x - settings["gap"]) / 2
    half_y = (size_y - settings["gap"]) / 2

    squares = []
    for column, row, accent in sorted(cells):
        x = (column - offset + 0.5) * cell
        y = (row - offset + 0.5) * cell
        if accent:
            cx, cy = transform(x, y)
        else:
            cx, cy = origin[0] + x / cell * size_x, origin[1] + y / cell * size_y
        squares.append(polygon([
            (cx - half_x, cy - half_y), (cx + half_x, cy - half_y),
            (cx + half_x, cy + half_y), (cx - half_x, cy + half_y),
        ]))
    return union_all(squares)
