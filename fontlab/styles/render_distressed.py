import random

from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_distressed(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    body = union_all([
        stroked(contours, weight, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, weight * 0.58) for x, y in glyph_dots(glyph, transform)],
    ])
    left, bottom, right, top = body.bounds
    if right <= left:
        return body

    chance = random.Random(glyph["width"] * 7919 + len(glyph["strokes"]) * 104729)
    count = int((right - left) * (top - bottom) / 10000 * settings["density"])
    specks = union_all(
        circle(chance.uniform(left, right), chance.uniform(bottom, top), chance.uniform(*settings["speck"]))
        for _ in range(count)
    )
    return op(body, specks, PathOp.DIFFERENCE)
