from .polar_point import polar_point


def make_snowflake():
    strokes = []
    for spoke in range(6):
        angle = 90 + spoke * 60
        strokes.append([("M", 280, 350), ("L", *polar_point(280, 350, 280, angle))])
        base = polar_point(280, 350, 165, angle)
        for side in (-45, 45):
            strokes.append([("M", *base), ("L", *polar_point(base[0], base[1], 95, angle + side))])
    return {"width": 560, "uniform": True, "weight": 0.5, "strokes": strokes}
