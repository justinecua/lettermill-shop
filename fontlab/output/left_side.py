from fontTools.pens.boundsPen import BoundsPen


def left_side(path):
    pen = BoundsPen(None)
    path.draw(pen)
    return round(pen.bounds[0]) if pen.bounds else 0
