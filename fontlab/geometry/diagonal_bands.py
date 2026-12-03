from .polygon import polygon
from .union_all import union_all


def diagonal_bands(width, period, left=-400, right=1600, bottom=-400, top=1300):
    rise = top - bottom
    starts = range(left - rise, right, period)
    return union_all(
        polygon([(x, bottom), (x + width, bottom), (x + width + rise, top), (x + rise, top)])
        for x in starts
    )
