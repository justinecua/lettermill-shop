def advance_width(glyph, inset, x_scale, side):
    return round(2 * side + 2 * inset * glyph.get("weight", 1) + glyph["width"] * x_scale)
