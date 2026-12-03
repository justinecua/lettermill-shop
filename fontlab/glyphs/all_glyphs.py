from constants.glyphs import GLYPHS

from .make_snowflake import make_snowflake
from .make_star import make_star


def all_glyphs():
    return {**GLYPHS, "star": make_star(), "snowflake": make_snowflake()}
