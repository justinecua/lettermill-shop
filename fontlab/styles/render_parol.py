from pathops import LineCap, LineJoin, PathOp, op

from geometry.glyph_dots import glyph_dots
from geometry.polygon import polygon
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 2.2


def render_parol(glyph, transform, settings):
    weight = settings["weight"] * glyph.get("weight", 1)
    contours = skeleton_contours(glyph, transform, faceted=True)
    size = weight * 0.68

    outer = union_all([
        stroked(contours, weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *[
            polygon([(x + size, y + size * 0.1), (x, y + size), (x - size, y + size * 0.1), (x, y - size * 0.8)])
            for x, y in glyph_dots(glyph, transform)
        ],
    ])
    if glyph.get("uniform") or not settings["groove"]:
        return outer
    groove = stroked(contours, settings["groove"], LineCap.BUTT_CAP, LineJoin.MITER_JOIN, MITER_LIMIT)
    return op(outer, groove, PathOp.DIFFERENCE)
