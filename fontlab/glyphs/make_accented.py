from constants.glyphs import ACCENT_MARKS, GLYPHS
from constants.metrics import ACCENT_FROM


def make_accented(base_name, mark_name):
    base = GLYPHS[base_name]
    mark = ACCENT_MARKS[mark_name]
    middle = base["width"] / 2
    strokes = [
        [(command[0], *[value + middle if index % 2 == 0 else value for index, value in enumerate(command[1:])])
         for command in stroke]
        for stroke in mark["strokes"]
    ]
    return {
        **base,
        "lower": base_name.islower(),
        "strokes": base["strokes"] + strokes,
        "dots": [dot for dot in base.get("dots", []) if dot[1] < ACCENT_FROM] + [(x + middle, y) for x, y in mark["dots"]],
    }
