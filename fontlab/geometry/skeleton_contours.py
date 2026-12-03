import math

from .ellipse_point import ellipse_point
from .faceted_arc import faceted_arc
from .smooth_arc import smooth_arc


def skeleton_contours(glyph, transform, faceted):
    contours = []
    for stroke in glyph["strokes"]:
        start = None
        current = None
        segments = []
        closed = False
        for command in stroke:
            kind = command[0]
            if kind == "M":
                start = current = command[1:3]
            elif kind == "L":
                segments.append(("L", command[1:3]))
                current = command[1:3]
            elif kind == "C":
                segments.append(("C", command[1:3], command[3:5], command[5:7]))
                current = command[5:7]
            elif kind == "A":
                cx, cy, rx, ry, a0, a1 = command[1:]
                if faceted:
                    arc, arc_start = faceted_arc(cx, cy, rx, ry, a0, a1)
                else:
                    arc, arc_start = smooth_arc(cx, cy, rx, ry, a0, a1), ellipse_point(cx, cy, rx, ry, a0)
                if current is None:
                    start = current = arc_start
                elif math.dist(current, arc_start) > 0.5:
                    segments.append(("L", arc_start))
                segments.extend(arc)
                current = arc[-1][-1]
            elif kind == "Z":
                closed = True
        contours.append({
            "start": transform(*start),
            "segments": [(segment[0], *[transform(*point) for point in segment[1:]]) for segment in segments],
            "closed": closed,
        })
    return contours
