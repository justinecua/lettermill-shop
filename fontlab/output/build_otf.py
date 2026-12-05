from fontTools.pens.t2CharStringPen import T2CharStringPen

from .finish_builder import finish_builder
from .postscript_name import postscript_name
from .start_builder import start_builder


def build_otf(font, shapes, folder):
    builder, metrics = start_builder(shapes, is_ttf=False)
    charstrings = {}
    for name, (path, advance) in shapes.items():
        pen = T2CharStringPen(advance, None)
        path.draw(pen)
        charstrings[name] = pen.getCharString()
    builder.setupCFF(postscript_name(font), {"FullName": f"{font['family']} Regular"}, charstrings, {})
    finish_builder(builder, font, metrics, shapes)
    target = folder / f"{postscript_name(font)}.otf"
    builder.save(target)
    return target
