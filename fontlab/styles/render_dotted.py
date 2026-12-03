import math

from geometry.circle import circle
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.points_along import points_along
from geometry.skeleton_contours import skeleton_contours
from geometry.split_runs import split_runs
from geometry.union_all import union_all


def render_dotted(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    radius = settings["dot"] * max(scale, 0.7)
    spacing = settings["spacing"] * max(scale, 0.7)
    contours = skeleton_contours(glyph, transform, faceted=False)

    centers = []
    for contour in contours:
        points = flatten(contour)
        runs = [points] if contour["closed"] else split_runs(points)
        for run in runs:
            for point in points_along(run, spacing, contour["closed"] and len(runs) == 1):
                if all(math.dist(point, other) > spacing * 0.6 for other in centers):
                    centers.append(point)
    centers += glyph_dots(glyph, transform)
    return union_all(circle(x, y, radius) for x, y in centers)
