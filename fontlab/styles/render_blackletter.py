from geometry.flatten import flatten
from geometry.glyph_dots import glyph_dots
from geometry.nib_corners import nib_corners
from geometry.nib_sweep import nib_sweep
from geometry.polygon import polygon
from geometry.skeleton_contours import skeleton_contours
from geometry.union_all import union_all


def render_blackletter(glyph, transform, settings):
    length = settings["nib"] * glyph.get("weight", 1) ** 0.5
    contours = skeleton_contours(glyph, transform, faceted=True)
    diamond = length * settings["dot"]
    lozenge = length * settings["foot"]

    feet = []
    if not glyph.get("uniform"):
        for contour in contours:
            if contour["closed"]:
                continue
            points = flatten(contour)
            for (x, y), (nx, ny) in ((points[0], points[1]), (points[-1], points[-2])):
                if abs(ny - y) > abs(nx - x) * 2:
                    feet.append(polygon(nib_corners(x, y, lozenge, lozenge, 45)))

    return union_all([
        nib_sweep(contours, length, settings["hairline"], settings["angle"]),
        *feet,
        *[polygon(nib_corners(x, y, diamond, diamond, 45)) for x, y in glyph_dots(glyph, transform)],
    ])
