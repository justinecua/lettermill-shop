import re

from kislapProj.validators import fail

SLUG_PATTERN = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")


def clean_slug(value, message, **extra):
    if not isinstance(value, str) or len(value) > 60 or not SLUG_PATTERN.fullmatch(value):
        fail(message, **extra)
    return value
