from pathops import LineCap, LineJoin

from geometry.circle import circle
from geometry.exit_curls import exit_curls
from geometry.glyph_dots import glyph_dots
from geometry.pressure_stroke import pressure_stroke
from geometry.skeleton_contours import skeleton_contours
from geometry.stroked import stroked
from geometry.union_all import union_all


def render_script(glyph, transform, settings):
    scale = glyph.get("weight", 1)
    thick = settings["thick"] * scale
    hair = settings["hair"]
    contours = skeleton_contours(glyph, transform, faceted=False)
    curls = exit_curls(glyph, transform, contours, thick, settings["curl"]) if settings["curl"] else []

    return union_all([
        pressure_stroke(contours, thick, hair, settings["axis"], settings["power"], settings["taper"]),
        *([stroked(curls, hair, LineCap.ROUND_CAP, LineJoin.ROUND_JOIN)] if curls else []),
        *[circle(x, y, thick * settings["dot"]) for x, y in glyph_dots(glyph, transform)],
    ])
