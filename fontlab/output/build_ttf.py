from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen

from .finish_builder import finish_builder
from .postscript_name import postscript_name
from .start_builder import start_builder

CURVE_ERROR = 0.8


def build_ttf(font, shapes, folder):
    builder, metrics = start_builder(shapes, is_ttf=True)
    glyphs = {}
    for name, (path, _) in shapes.items():
        pen = TTGlyphPen(None)
        path.draw(Cu2QuPen(pen, max_err=CURVE_ERROR, reverse_direction=True))
        glyphs[name] = pen.glyph()
    builder.setupGlyf(glyphs)
    finish_builder(builder, font, metrics, shapes)
    target = folder / f"{postscript_name(font)}.ttf"
    builder.save(target)
    return target
