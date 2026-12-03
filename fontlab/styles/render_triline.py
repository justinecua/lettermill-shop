from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_triline(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    line = settings["line"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)

    def body(width):
        return union_all([
            stroked(contours, width, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
            *[circle(x, y, width * 0.56) for x, y in dots],
        ])

    ring = op(body(weight), body(weight - 2 * line), PathOp.DIFFERENCE)
    middle = op(body(line), body(weight - 4 * line), PathOp.INTERSECTION)
    return op(ring, middle, PathOp.UNION)
