from kislapProj.db import endpoint, fetch_one
from kislapProj.validators import fail

from .. import sql
from ..messages import FILE_MISSING, FONT_NOT_FOUND
from ..options import FONT_KINDS
from ..validators import clean_font_kind, clean_slug
from .private_file import private_file


@endpoint()
def get_font_file(data):
    slug = clean_slug(data.get("slug"), FONT_NOT_FOUND, not_found=True)
    kind = clean_font_kind(data.get("kind"))

    font = fetch_one(sql.FONT_FILES, [slug])

    if not font:
        fail(FONT_NOT_FOUND, not_found=True)
    path = private_file("fonts", slug, font[f"{kind}_file"])
    if not path:
        fail(FILE_MISSING)

    return {"path": path, "name": path.name, "content_type": FONT_KINDS[kind]}
