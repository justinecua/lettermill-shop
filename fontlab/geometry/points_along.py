import math


def points_along(run, spacing, closed):
    lengths = [0]
    for a, b in zip(run, run[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    total = lengths[-1]
    if total < 1:
        return [run[0]]
    count = max(1, round(total / spacing))
    stops = [total * i / count for i in range(count if closed else count + 1)]
    placed = []
    segment = 0
    for stop in stops:
        while segment < len(lengths) - 2 and lengths[segment + 1] < stop:
            segment += 1
        span = lengths[segment + 1] - lengths[segment] or 1
        t = (stop - lengths[segment]) / span
        a, b = run[segment], run[segment + 1]
        placed.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return placed
