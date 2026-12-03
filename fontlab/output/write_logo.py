import json

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

from constants.paths import PREVIEWS
from constants.samples import LOGO_FONTS, LOGO_GAP, LOGO_TEXT


def write_logo(built):
    otf_paths = {font["slug"]: files["otf"] for font, files in built}
    letters = []
    for character, slug in zip(LOGO_TEXT, LOGO_FONTS):
        font = TTFont(otf_paths[slug])
        glyph_set = font.getGlyphSet()
        glyph = glyph_set[font.getBestCmap()[ord(character)]]
        bounds = BoundsPen(glyph_set)
        glyph.draw(bounds)
        letters.append((glyph_set, glyph, bounds.bounds))
    top = max(box[3] for _, _, box in letters)
    bottom = min(box[1] for _, _, box in letters)
    commands = []
    x = 0
    for glyph_set, glyph, box in letters:
        pen = SVGPathPen(glyph_set, lambda number: f"{number:.0f}")
        glyph.draw(TransformPen(pen, (1, 0, 0, -1, x - box[0], top)))
        commands.append(pen.getCommands())
        x += box[2] - box[0] + LOGO_GAP
    logo = {"text": LOGO_TEXT, "width": round(x - LOGO_GAP), "height": round(top - bottom), "d": "".join(commands)}
    target = PREVIEWS / "logo.json"
    target.write_text(json.dumps(logo, separators=(",", ":")))
    return target
