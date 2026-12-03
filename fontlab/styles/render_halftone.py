import math

from pathops import LineCap, LineJoin, Path, PathOp, op

from constants.metrics import CAP
from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6


def render_halftone(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)
    body = clip_to_cap(union_all([
        stroked(contours, weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *[circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ]), glyph)
    if not body.bounds or body.bounds == (0, 0, 0, 0):
        return body

    left, bottom, right, top = body.bounds
    pitch = settings["pitch"]
    screen = Path()
    for row in range(math.floor(bottom / pitch) - 1, math.ceil(top / pitch) + 2):
        y = row * pitch
        fill = min(max(1 - y / CAP, 0), 1)
        radius = pitch * 0.5 * (settings["smallest"] + (settings["largest"] - settings["smallest"]) * fill)
        offset = pitch / 2 if row % 2 else 0
        for column in range(math.floor(left / pitch) - 1, math.ceil(right / pitch) + 2):
            screen.addPath(circle(column * pitch + offset, y, radius))
    return op(body, screen, PathOp.INTERSECTION)
