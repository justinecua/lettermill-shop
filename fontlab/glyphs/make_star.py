from .polar_point import polar_point


def make_star():
    points = [polar_point(300, 350, 310 if i % 2 == 0 else 130, 90 + i * 36) for i in range(10)]
    stroke = [("M", *points[0])] + [("L", *point) for point in points[1:]] + [("Z",)]
    return {"width": 600, "uniform": True, "weight": 0.62, "strokes": [stroke]}
