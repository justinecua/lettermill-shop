from pathops import LineCap, LineJoin, PathOp, op

from constants.metrics import CAP
from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.polygon import polygon
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6
SHORTEST = 0.6


def render_stencil(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    gap = settings["gap"] * scale
    cap = LineCap.ROUND_CAP if settings.get("round") else LineCap.SQUARE_CAP
    join = LineJoin.ROUND_JOIN if settings.get("round") else LineJoin.MITER_JOIN
    contours = skeleton_contours(glyph, transform, faceted=False)
    heights = [y for contour in contours for _, y in flatten(contour)]
    tall = max(heights, default=0) - min(heights, default=0) > (transform(0, CAP)[1] - transform(0, 0)[1]) * SHORTEST

    pieces = []
    for index, contour in enumerate(contours):
        piece = stroked([contour], weight, cap, join, MITER_LIMIT)
        if index and tall:
            earlier = stroked(contours[:index], weight + 2 * gap, cap, join, MITER_LIMIT)
            piece = op(piece, earlier, PathOp.DIFFERENCE)
        if contour["closed"]:
            points = flatten(contour)
            xs = [x for x, _ in points]
            ys = [y for _, y in points]
            middle = (min(xs) + max(xs)) / 2
            bottom = min(ys) - weight
            top = max(ys) + weight
            bridge = polygon([(middle - gap, bottom), (middle + gap, bottom), (middle + gap, top), (middle - gap, top)])
            piece = op(piece, bridge, PathOp.DIFFERENCE)
        pieces.append(piece)

    pieces += [circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)]
    shape = union_all(pieces)
    return shape if settings.get("round") else clip_to_cap(shape, glyph)
