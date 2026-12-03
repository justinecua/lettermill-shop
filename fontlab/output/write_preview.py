import json

from constants.paths import PREVIEWS
from constants.samples import PHRASE_LINES, PREVIEW_LINES

from .block_path import block_path
from .text_path import text_path


def write_preview(font, otf_path):
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    preview = {
        "slug": font["slug"],
        "family": font["family"],
        "hero": text_path(otf_path, font["hero"]),
        "phrase": block_path(otf_path, PHRASE_LINES),
        "lines": [text_path(otf_path, line) for line in PREVIEW_LINES],
    }
    (PREVIEWS / f"{font['slug']}.json").write_text(json.dumps(preview, separators=(",", ":")))
