import math

from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.points_along import points_along
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all

STEP = 16


def render_wobble(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    amount = settings["amount"] * max(scale, 0.6)
    wave = settings["wave"]
    phase = glyph["width"] * 0.37

    wobbly = []
    for contour in skeleton_contours(glyph, transform, faceted=False):
        points = points_along(flatten(contour), STEP, False)
        for drift in range(settings.get("passes", 1)):
            shift = phase + drift * 2.3
            moved = [
                (x + amount * math.sin(y / wave + shift), y + amount * math.sin(x / (wave * 1.3) + shift * 1.7))
                for x, y in points
            ]
            wobbly.append({"start": moved[0], "segments": [("L", point) for point in moved[1:]], "closed": contour["closed"]})

    return union_all([
        stroked(wobbly, weight, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
        *[circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ])
