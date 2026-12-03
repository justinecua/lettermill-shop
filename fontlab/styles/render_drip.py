from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.points_along import points_along
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

DRIP_LENGTHS = [1.0, 0.4, 0.75, 0.55, 0.9]


def render_drip(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)
    floor = transform(0, 0)[1]
    shapes = [
        stroked(contours, weight, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, weight * 0.58) for x, y in dots],
    ]

    if not glyph.get("uniform"):
        low = []
        for contour in contours:
            for x, y in points_along(flatten(contour), weight * 0.5, contour["closed"]):
                if y < floor + weight * 0.4:
                    low.append((x, y))
        chosen = []
        for x, y in sorted(low):
            if all(abs(x - other) > weight * 2.2 for other, _ in chosen):
                chosen.append((x, y))
        for index, (x, y) in enumerate(chosen[:1 + (glyph["width"] // 20) % settings["most"]]):
            length = settings["length"] * DRIP_LENGTHS[(index + glyph["width"]) % len(DRIP_LENGTHS)] * scale
            end = y - length
            shapes.append(stroked(
                [{"start": (x, y), "segments": [("L", (x, end))], "closed": False}],
                weight * settings["neck"], LineCap.ROUND_CAP, LineJoin.ROUND_JOIN,
            ))
            shapes.append(circle(x, end, weight * settings["drop"]))

    return union_all(shapes)
