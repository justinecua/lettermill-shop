from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_rounded(glyph, transform, settings):
    weight = settings["weight"] * glyph.get("weight", 1)
    contours = skeleton_contours(glyph, transform, faceted=False)

    return union_all([
        stroked(contours, weight, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ])
