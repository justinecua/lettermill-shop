from pathops import PathOp, op

from constants.metrics import CAP

from .polygon import polygon

FAR = 100000


def clip_to_cap(shape, glyph):
    ys = []
    for stroke in glyph["strokes"]:
        for command in stroke:
            if command[0] == "A":
                ys += [command[2] - command[4], command[2] + command[4]]
            elif command[0] != "Z":
                ys += command[2::2]
    ys += [y for _, y in glyph.get("dots", [])]
    if glyph.get("uniform") or not ys:
        return shape
    bottom = 0 if min(ys) >= 0 else -FAR
    top = CAP if max(ys) <= CAP else FAR
    return op(shape, polygon([(-FAR, bottom), (FAR, bottom), (FAR, top), (-FAR, top)]), PathOp.INTERSECTION)
