from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.diagonal_bands import diagonal_bands
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_candy(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    rim = settings["rim"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    dots = glyph_dots(glyph, transform)
    dot_radius = weight * 0.58

    outer = union_all([
        stroked(contours, weight, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, dot_radius) for x, y in dots],
    ])
    inner = union_all([
        stroked(contours, weight - 2 * rim, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, dot_radius - rim) for x, y in dots],
    ])
    gaps = op(inner, diagonal_bands(settings["band"], settings["period"]), PathOp.DIFFERENCE)
    return op(outer, gaps, PathOp.DIFFERENCE)
