from pathops import Path, PathOp, op


def union_all(paths):
    shape = Path()
    for path in paths:
        shape = op(shape, path, PathOp.UNION)
    return shape
