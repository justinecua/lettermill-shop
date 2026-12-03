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
SLICES = [(-1.0, 0.18, 0), (0.18, 0.3, 1), (0.3, 0.56, 0), (0.56, 0.66, -1), (0.66, 0.84, 0), (0.84, 2.0, 0.5)]


def render_glitch(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    direction = 1 if glyph["width"] % 2 else -1
    gap = settings["gap"]

    pieces = []
    for low, high, push in SLICES:
        shift = settings["shift"] * push * direction

        def moved(x, y):
            px, py = transform(x, y)
            return px + shift, py

        body = clip_to_cap(union_all([
            stroked(skeleton_contours(glyph, moved, faceted=False), weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
            *[circle(x + shift, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
        ]), glyph)
        band = polygon([(-FAR, low * CAP + gap / 2), (FAR, low * CAP + gap / 2), (FAR, high * CAP - gap / 2), (-FAR, high * CAP - gap / 2)])
        pieces.append(op(body, band, PathOp.INTERSECTION))
    return union_all(pieces)
