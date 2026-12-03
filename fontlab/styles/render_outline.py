from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6


def render_outline(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    line = settings["line"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)
    radius = weight * settings["dot"]
    cap = LineCap.ROUND_CAP if settings.get("round") else LineCap.SQUARE_CAP
    join = LineJoin.ROUND_JOIN if settings.get("round") else LineJoin.MITER_JOIN

    outer = union_all([
        stroked(contours, weight, cap, join, MITER_LIMIT),
        *[circle(x, y, radius) for x, y in dots],
    ])
    if not settings.get("round"):
        outer = clip_to_cap(outer, glyph)
    inner = union_all([
        stroked(contours, weight - 2 * line, cap, join, MITER_LIMIT),
        *[circle(x, y, radius - line) for x, y in dots],
    ])
    return op(outer, inner, PathOp.DIFFERENCE)
