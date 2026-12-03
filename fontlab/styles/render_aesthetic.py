from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.nib_sweep import nib_sweep
from geometry.skeleton_contours import skeleton_contours
from geometry.union_all import union_all


def render_aesthetic(glyph, transform, settings):
    scale = glyph.get("weight", 1) ** 0.5
    length = settings["nib"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)

    return union_all([
        nib_sweep(contours, length, settings["hairline"], settings["angle"]),
        *[circle(x, y, length * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ])
