from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.slab_serifs import slab_serifs
from geometry.stroked import stroked
from geometry.union_all import union_all

MITER_LIMIT = 1.6


def render_slab(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)

    return clip_to_cap(union_all([
        stroked(contours, weight, LineCap.SQUARE_CAP, LineJoin.MITER_JOIN, MITER_LIMIT),
        *slab_serifs(
            glyph, transform, contours, weight / 2, weight / 2,
            settings["reach"] * scale, settings["slab"] * scale, weight * settings["ball"],
        ),
        *[circle(x, y, weight * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ]), glyph)
