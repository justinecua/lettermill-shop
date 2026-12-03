from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_bubble(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    rim = settings["rim"] * scale
    gap = settings["gap"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)
    dot_radius = weight * 0.56

    def body(width, radius):
        return union_all([
            stroked(contours, width, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
            *[circle(x, y, radius) for x, y in dots],
        ])

    ring = op(body(weight, dot_radius), body(weight - 2 * rim, dot_radius - rim), PathOp.DIFFERENCE)
    core = body(weight - 2 * rim - 2 * gap, dot_radius - rim - gap)
    return op(ring, core, PathOp.UNION)
