from pathops import Path

from geometry.advance_width import advance_width
from geometry.make_transform import make_transform
from glyphs.all_glyphs import all_glyphs
from glyphs.notdef import notdef
from styles.render_glyph import render_glyph

NOTDEF_WIDTH = 500


def render_glyphs(font):
    shapes = {".notdef": (notdef(), NOTDEF_WIDTH), "space": (Path(), font.get("mono") or font["space"])}
    for name, glyph in all_glyphs().items():
        x_scale = font["x_scale"]
        side = font["side"]
        advance = advance_width(glyph, font["inset"], x_scale, side)
        if font.get("mono"):
            padding = 2 * font["inset"] * glyph.get("weight", 1)
            room = font["mono"] - 2 * side - padding
            x_scale = min(x_scale, room / max(glyph["width"], 1))
            side = (font["mono"] - padding - glyph["width"] * x_scale) / 2
            advance = font["mono"]
        transform = make_transform(glyph, font["inset"], x_scale, side, font.get("slant", 0))
        shapes[name] = (render_glyph(font["style"], glyph, transform, font["settings"]), advance)
    return shapes
