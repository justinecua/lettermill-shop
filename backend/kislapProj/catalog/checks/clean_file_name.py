import re

from kislapProj.validators import fail

from ..messages import BAD_MANIFEST

FILE_NAME_PATTERN = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,199}")


def clean_file_name(value):
    if not isinstance(value, str) or not FILE_NAME_PATTERN.fullmatch(value) or ".." in value:
        fail(BAD_MANIFEST)
    return value
