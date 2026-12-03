def glyph_dots(glyph, transform):
    return [transform(x, y) for x, y in glyph.get("dots", [])]
