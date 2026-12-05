import math

from pathops import FillType, Path

from .convex_hull import convex_hull
from .flatten import flatten
from .points_along import points_along
from .split_runs import split_runs

RIM_POINTS = 14
STEP = 8
CORNER = 50


def pressure_stroke(contours, thick, hair, axis, power, taper):
    axis_x, axis_y = math.sin(math.radians(axis)), math.cos(math.radians(axis))
    shape = Path(fillType=FillType.WINDING)
    runs = []
    for contour in contours:
        points = flatten(contour)
        pieces = split_runs(points, CORNER) if len(points) > 2 else [points]
        whole = contour["closed"] and len(pieces) == 1
        runs += [(piece, whole) for piece in pieces]
    for run, whole in runs:
        samples = points_along(run, STEP, False)
        if len(samples) < 2:
            samples = samples * 2
        lengths = [0]
        for a, b in zip(samples, samples[1:]):
            lengths.append(lengths[-1] + math.dist(a, b))
        total = lengths[-1] or 1
        rims = []
        for index, (x, y) in enumerate(samples):
            before = samples[max(index - 1, 0)]
            after = samples[min(index + 1, len(samples) - 1)]
            dx, dy = after[0] - before[0], after[1] - before[1]
            length = math.hypot(dx, dy) or 1
            along = abs(dx * axis_x + dy * axis_y) / length
            ends = 1 if whole else min(1, lengths[index] / taper, (total - lengths[index]) / taper)
            radius = (hair + (thick - hair) * along ** power * ends ** 0.7) / 2
            rims.append([
                (x + radius * math.cos(2 * math.pi * k / RIM_POINTS), y + radius * math.sin(2 * math.pi * k / RIM_POINTS))
                for k in range(RIM_POINTS)
            ])
        for a, b in zip(rims, rims[1:]):
            hull = convex_hull(a + b)
            shape.moveTo(*hull[0])
            for point in hull[1:]:
                shape.lineTo(*point)
            shape.close()
    shape.simplify()
    return shape
