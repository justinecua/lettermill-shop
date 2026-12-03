import math

from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.points_along import points_along
from geometry.skeleton_contours import skeleton_contours
from geometry.split_runs import split_runs
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_ilaw(glyph, transform, settings):
    uniform = glyph.get("uniform", False)
    radius = settings["bulb"] * (0.8 if uniform else 1)
    spacing = settings["spacing"] * (0.75 if uniform else 1)
    contours = skeleton_contours(glyph, transform, faceted=False)

    centers = []
    for contour in contours:
        points = flatten(contour)
        runs = [points] if contour["closed"] else split_runs(points)
        for run in runs:
            for point in points_along(run, spacing, contour["closed"] and len(runs) == 1):
                if all(math.dist(point, other) > spacing * 0.62 for other in centers):
                    centers.append(point)

    bulbs = [(x, y, radius) for x, y in centers]
    bulbs += [(x, y, radius * 1.12) for x, y in glyph_dots(glyph, transform)]
    wire_width = settings["wire"] * max(glyph.get("weight", 1), 0.8)
    wire = stroked(contours, wire_width, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN)
    lit = union_all([wire, *[circle(x, y, size) for x, y, size in bulbs]])
    shines = union_all(circle(x - size * 0.34, y + size * 0.34, settings["shine"]) for x, y, size in bulbs)
    return op(lit, shines, PathOp.DIFFERENCE)
