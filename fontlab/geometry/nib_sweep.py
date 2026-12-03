from pathops import FillType, Path

from .convex_hull import convex_hull
from .flatten import flatten
from .nib_corners import nib_corners


def nib_sweep(contours, length, thickness, angle):
    shape = Path(fillType=FillType.WINDING)
    for contour in contours:
        points = flatten(contour)
        if len(points) == 1:
            points = points * 2
        for a, b in zip(points, points[1:]):
            hull = convex_hull(nib_corners(*a, length, thickness, angle) + nib_corners(*b, length, thickness, angle))
            shape.moveTo(*hull[0])
            for point in hull[1:]:
                shape.lineTo(*point)
            shape.close()
    shape.simplify()
    return shape
