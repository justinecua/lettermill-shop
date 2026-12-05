from constants.glyphs import ACCENTED, GLYPHS

from .make_accented import make_accented
from .make_snowflake import make_snowflake
from .make_star import make_star


def all_glyphs():
    accented = {name: make_accented(base, mark) for name, (base, mark) in ACCENTED.items()}
    return {**GLYPHS, **accented, "star": make_star(), "snowflake": make_snowflake()}
