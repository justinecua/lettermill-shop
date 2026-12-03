import math


def flatten(contour, steps=24):
    points = [contour["start"]]
    for segment in contour["segments"]:
        if segment[0] == "L":
            points.append(segment[1])
            continue
        p0 = points[-1]
        p1, p2, p3 = segment[1:]
        for index in range(1, steps + 1):
            t = index / steps
            mt = 1 - t
            points.append((
                mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
                mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1],
            ))
    if contour["closed"] and math.dist(points[0], points[-1]) > 0.5:
        points.append(points[0])
    return points
