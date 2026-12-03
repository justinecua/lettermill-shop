from fontTools.fontBuilder import FontBuilder

from constants.metrics import UNITS

from .character_map import character_map
from .left_side import left_side


def start_builder(shapes, is_ttf):
    builder = FontBuilder(UNITS, isTTF=is_ttf)
    metrics = {name: (advance, left_side(path)) for name, (path, advance) in shapes.items()}
    builder.setupGlyphOrder(list(metrics))
    builder.setupCharacterMap(character_map())
    return builder, metrics
