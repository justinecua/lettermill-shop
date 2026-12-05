import json

from constants.categories import STYLE_CATEGORIES
from constants.paths import CATALOG

from .character_map import character_map


def write_catalog(fonts):
    catalog = {
        "fonts": [
            {
                "slug": font["slug"],
                "family": font["family"],
                "description": font["description"],
                "category": STYLE_CATEGORIES[font["style"]],
                "character_count": len(character_map()),
            }
            for font in fonts
        ],
    }
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CATALOG.write_text(json.dumps(catalog, indent=2) + "\n")
    return CATALOG
