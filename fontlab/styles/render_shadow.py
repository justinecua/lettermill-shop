from pathops import LineCap, LineJoin, PathOp, op

from geometry.circle import circle
from geometry.glyph_dots import glyph_dots
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_shadow(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    weight = settings["weight"] * scale
    depth = settings["depth"] * scale
    gap = settings["gap"] * scale
    steps = settings["steps"]
    dots = glyph_dots(glyph, transform)
    dot_radius = weight * 0.58

    def body(width, radius, shift):
        def moved(x, y):
            px, py = transform(x, y)
            return px + shift, py - shift

        return union_all([
            stroked(skeleton_contours(glyph, moved, faceted=False), width, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN),
            *[circle(x + shift, y - shift, radius) for x, y in dots],
        ])

    front = body(weight, dot_radius, 0)
    face = front
    if settings.get("line"):
        line = settings["line"] * scale
        face = op(front, body(weight - 2 * line, dot_radius - line, 0), PathOp.DIFFERENCE)
    block = union_all(body(weight, dot_radius, depth * index / steps) for index in range(1, steps + 1))
    halo = body(weight + 2 * gap, dot_radius + gap, 0)
    return op(face, op(block, halo, PathOp.DIFFERENCE), PathOp.UNION)
