from kislapProj.validators import fail

from ..messages import BAD_FONT_KIND
from ..options import FONT_KINDS


def clean_font_kind(value):
    if value not in FONT_KINDS:
        fail(BAD_FONT_KIND)
    return value
