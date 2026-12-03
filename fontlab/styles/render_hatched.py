from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.diagonal_bands import diagonal_bands
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6


def render_hatched(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    line = settings["line"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)
    radius = weight * settings["dot"]

    outer = clip_to_cap(union_all([
        stroked(contours, weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *[circle(x, y, radius) for x, y in dots],
    ]), glyph)
    inner = union_all([
        stroked(contours, weight - 2 * line, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *[circle(x, y, radius - line) for x, y in dots],
    ])
    hatch = op(inner, diagonal_bands(settings["hatch"], settings["period"]), PathOp.INTERSECTION)
    return op(op(outer, inner, PathOp.DIFFERENCE), hatch, PathOp.UNION)
