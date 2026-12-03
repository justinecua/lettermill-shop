import math

from pathops import FillType, Path

from geometry.circle import circle
from geometry.convex_hull import convex_hull
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.points_along import points_along
from geometry.skeleton_contours import skeleton_contours
from geometry.split_runs import split_runs
from geometry.union_all import union_all

RIM_POINTS = 16
STEP = 10


def render_taper(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    half = settings["weight"] * scale / 2
    thin = settings["thin"]
    contours = skeleton_contours(glyph, transform, faceted=False)

    shape = Path(fillType=FillType.WINDING)
    for contour in contours:
        points = flatten(contour)
        runs = split_runs(points) if settings["split"] and not contour["closed"] else [points]
        for run in runs:
            samples = points_along(run, STEP, False)
            count = max(len(samples) - 1, 1)
            rims = []
            for index, (x, y) in enumerate(samples):
                t = index / count
                if settings["flare"]:
                    swell = abs(2 * t - 1) ** settings["curve"]
                else:
                    swell = math.sin(math.pi * t) ** settings["curve"]
                radius = half * (thin + (1 - thin) * swell)
                rims.append([
                    (x + radius * math.cos(2 * math.pi * k / RIM_POINTS), y + radius * math.sin(2 * math.pi * k / RIM_POINTS))
                    for k in range(RIM_POINTS)
                ])
            for a, b in zip(rims, rims[1:] or rims):
                hull = convex_hull(a + b)
                shape.moveTo(*hull[0])
                for point in hull[1:]:
                    shape.lineTo(*point)
                shape.close()
    shape.simplify()

    return union_all([shape, *[circle(x, y, half * settings["dot"]) for x, y in glyph_dots(glyph, transform)]])
