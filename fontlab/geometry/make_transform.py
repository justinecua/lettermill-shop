import math

from constants.metrics import ACCENT_FROM, ACCENT_GAP, CAP


def make_transform(glyph, inset, x_scale, side, slant=0):
    left = side + inset * glyph.get("weight", 1)
    lean = math.tan(math.radians(slant))

    if glyph.get("uniform"):
        return lambda x, y: (left + x * x_scale + (y - CAP / 2) * x_scale * lean, CAP / 2 + (y - CAP / 2) * x_scale)

    y_scale = (CAP - 2 * inset) / CAP

    def transform(x, y):
        if y >= ACCENT_FROM:
            top = CAP + ACCENT_GAP + inset + (y - 800) * y_scale
        else:
            top = inset + y * y_scale
        return left + x * x_scale + (top - CAP / 2) * lean, top

    return transform
