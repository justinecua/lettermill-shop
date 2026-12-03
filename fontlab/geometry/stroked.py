from pathops import Path, PathOp, op

from .contours_to_path import contours_to_path


def stroked(contours, width, cap, join, miter=4):
    shape = Path()
    for contour in contours:
        path = contours_to_path([contour])
        path.stroke(width, cap, join, miter)
        path.convertConicsToQuads()
        path.simplify()
        shape = op(shape, path, PathOp.UNION)
    return shape
