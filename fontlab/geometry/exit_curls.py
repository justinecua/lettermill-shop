import math

from .flatten import flatten


def exit_curls(glyph, transform, contours, reach, size):
    if glyph.get("uniform") or not contours:
        return []
    floor = transform(0, 0)[1]
    ends = []
    for contour in contours:
        if contour["closed"]:
            continue
        points = flatten(contour)
        if len(points) < 2:
            continue
        for end, inner in ((points[0], points[1]), (points[-1], points[-2])):
            rising = inner[1] - end[1]
            run = abs(inner[0] - end[0])
            if abs(end[1] - floor) < reach and rising > 0 and rising >= run * 0.5:
                ends.append(end)
    if not ends:
        return []
    x, y = max(ends)
    return [{
        "start": (x, y),
        "segments": [("C", (x, y - size * 0.22), (x + size * 0.3, y - size * 0.3), (x + size, y + size * 0.55))],
        "closed": False,
    }]
