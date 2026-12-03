import json

from constants.categories import STYLE_CATEGORIES
from constants.paths import FONT_FOLDER

from .character_map import character_map


def write_manifest(built, glyph_counts):
    manifest = {
        "fonts": [
            {
                "slug": font["slug"],
                "family": font["family"],
                "description": font["description"],
                "category": STYLE_CATEGORIES[font["style"]],
                "glyph_count": glyph_counts[font["slug"]],
                "character_count": len(character_map()),
                "files": {kind: path.name for kind, path in files.items()},
            }
            for font, files in built
        ],
    }
    target = FONT_FOLDER / "manifest.json"
    target.write_text(json.dumps(manifest, indent=2))
    return target
