from pathops import LineCap, LineJoin, PathOp, op

from constants.metrics import CAP
from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.glyph_dots import glyph_dots
from geometry.polygon import polygon
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6
FAR = 4000


def render_striped(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    body = clip_to_cap(union_all([
        stroked(contours, weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *[circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ]), glyph)

    period = CAP / settings["stripes"]
    gap = settings["gap"]
    cuts = union_all(
        polygon([(-FAR, row * period - gap), (FAR, row * period - gap), (FAR, row * period), (-FAR, row * period)])
        for row in range(-settings["stripes"], 3 * settings["stripes"])
        if row * period > settings["solid"] * CAP
    )
    return op(body, cuts, PathOp.DIFFERENCE)
