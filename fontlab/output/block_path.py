from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FIRST_BASELINE = 800
LINE_STEP = 1000
BOTTOM = 150


def block_path(font_file, lines):
    font = TTFont(font_file)
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    names = [[cmap.get(ord(character), ".notdef") for character in line] for line in lines]
    widths = [sum(glyph_set[name].width for name in line) for line in names]
    width = max(widths)
    pen = SVGPathPen(glyph_set, lambda number: f"{number:.0f}")
    for index, line in enumerate(names):
        x = (width - widths[index]) / 2
        baseline = FIRST_BASELINE + index * LINE_STEP
        for name in line:
            glyph_set[name].draw(TransformPen(pen, (1, 0, 0, -1, x, baseline)))
            x += glyph_set[name].width
    return {
        "text": " ".join(lines),
        "width": width,
        "height": FIRST_BASELINE + (len(lines) - 1) * LINE_STEP + BOTTOM,
        "d": pen.getCommands(),
    }
