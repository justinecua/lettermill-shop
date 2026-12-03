from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from constants.metrics import ASCENT, DESCENT


def text_path(font_file, text):
    font = TTFont(font_file)
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    pen = SVGPathPen(glyph_set, lambda number: f"{number:.0f}")
    x = 0
    for character in text:
        name = cmap.get(ord(character), ".notdef")
        glyph_set[name].draw(TransformPen(pen, (1, 0, 0, -1, x, ASCENT)))
        x += glyph_set[name].width
    return {"text": text, "width": x, "height": ASCENT - DESCENT, "d": pen.getCommands()}
