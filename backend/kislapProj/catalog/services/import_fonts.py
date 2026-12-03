from django.db import transaction
from django.utils import timezone

from kislapProj.db import endpoint, execute

from .. import sql
from ..validators import clean_manifest


@endpoint()
def import_fonts(manifest):
    manifest = clean_manifest(manifest)
    now = timezone.now()

    with transaction.atomic():
        for position, font in enumerate(manifest["fonts"]):
            execute(sql.UPSERT_FONT, [
                font["slug"],
                font["family"],
                font["description"],
                font["category"],
                font["glyph_count"],
                font["character_count"],
                font["files"]["otf"],
                font["files"]["ttf"],
                font["files"]["woff2"],
                font["files"]["zip"],
                position,
                now,
            ])
        execute(sql.DELETE_OTHER_FONTS, [[font["slug"] for font in manifest["fonts"]]])

    return {"fonts": len(manifest["fonts"])}
