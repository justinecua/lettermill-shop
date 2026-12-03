from geometry.polygon import polygon


def notdef():
    outer = polygon([(60, 0), (440, 0), (440, 700), (60, 700)])
    outer.addPath(polygon([(110, 50), (110, 650), (390, 650), (390, 50)]))
    return outer
