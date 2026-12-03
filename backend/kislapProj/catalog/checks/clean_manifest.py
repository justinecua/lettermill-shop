from kislapProj.validators import clean_text, fail

from ..messages import BAD_MANIFEST
from ..options import FONT_CATEGORIES, FONT_KINDS
from .clean_file_name import clean_file_name
from .clean_slug import clean_slug


def clean_manifest(manifest):
    if not isinstance(manifest, dict) or not isinstance(manifest.get("fonts"), list) or not manifest["fonts"]:
        fail(BAD_MANIFEST)
    fonts = []
    for entry in manifest["fonts"]:
        if not isinstance(entry, dict) or not isinstance(entry.get("files"), dict):
            fail(BAD_MANIFEST)
        counts = [entry.get("glyph_count"), entry.get("character_count")]
        if not all(isinstance(count, int) and 0 < count < 100000 for count in counts):
            fail(BAD_MANIFEST)
        if entry.get("category") not in FONT_CATEGORIES:
            fail(BAD_MANIFEST)
        fonts.append({
            "slug": clean_slug(entry.get("slug"), BAD_MANIFEST),
            "family": clean_text(entry.get("family"), "Font family", 120),
            "description": clean_text(entry.get("description"), "Font description", 300),
            "category": entry["category"],
            "glyph_count": counts[0],
            "character_count": counts[1],
            "files": {kind: clean_file_name(entry["files"].get(kind)) for kind in FONT_KINDS},
        })
    if len({font["slug"] for font in fonts}) != len(fonts):
        fail(BAD_MANIFEST)
    return {"fonts": fonts}
