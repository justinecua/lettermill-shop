from geometry.circle import circle
from geometry.clip_to_cap import clip_to_cap
from geometry.glyph_dots import glyph_dots
from geometry.nib_sweep import nib_sweep
from geometry.skeleton_contours import skeleton_contours
from geometry.slab_serifs import slab_serifs
from geometry.union_all import union_all


def render_didone(glyph, transform, settings):
    scale = glyph.get("weight", 1) ** 0.5
    stem = settings["stem"] * scale
    hairline = settings["hairline"] * scale
    contours = skeleton_contours(glyph, transform, faceted=False)

    return clip_to_cap(union_all([
        nib_sweep(contours, stem, hairline, 0),
        *slab_serifs(
            glyph, transform, contours, stem / 2, hairline / 2,
            settings["reach"] * scale, settings["serif"] * scale, stem * settings["ball"],
        ),
        *[circle(x, y, stem * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ]), glyph)
