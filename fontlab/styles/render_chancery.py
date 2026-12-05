from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.exit_curls import exit_curls
from geometry.glyph_dots import glyph_dots
from geometry.nib_sweep import nib_sweep
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_chancery(glyph, transform, settings):
    length = settings["nib"] * glyph.get("weight", 1) ** 0.5
    hair = settings["hairline"]
    contours = skeleton_contours(glyph, transform, faceted=False)
    curls = exit_curls(glyph, transform, contours, length, settings["curl"]) if settings["curl"] else []

    return union_all([
        nib_sweep(contours, length, hair, settings["angle"]),
        *([stroked(curls, hair * 1.6, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN)] if curls else []),
        *[circle(x, y, length * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ])
