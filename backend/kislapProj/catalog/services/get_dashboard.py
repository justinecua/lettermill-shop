from kislapProj.db import endpoint, fetch_all

from .. import sql
from ..options import BUNDLE_FILE, BUNDLE_FOLDER, FONT_KINDS
from .describe_file import describe_file
from .load_bundle import load_bundle


@endpoint()
def get_dashboard():
    fonts = fetch_all(sql.ALL_FONTS)

    return {
        "bundle": {**load_bundle(), "file": describe_file(BUNDLE_FOLDER, BUNDLE_FILE)},
        "fonts": [
            {
                "slug": font["slug"],
                "family": font["family"],
                "description": font["description"],
                "category": font["category"],
                "glyph_count": font["glyph_count"],
                "character_count": font["character_count"],
                "updated_at": font["updated_at"],
                "files": {
                    kind: describe_file("fonts", font["slug"], font[f"{kind}_file"])
                    for kind in FONT_KINDS
                },
            }
            for font in fonts
        ],
    }
