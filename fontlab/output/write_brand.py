import json

from constants.brand import (
    FAVICON_MARK, FAVICON_RADIUS, FAVICON_SIZE, INK, MARK_HALO, MARK_HUB, MARK_PATHS, MARK_SAILS, MARK_SIZE,
    MARK_TOWER, SNOW,
)
from constants.paths import MARK, PUBLIC


def write_brand():
    mark = {
        "size": MARK_SIZE,
        "paths": MARK_PATHS,
        "tower": MARK_TOWER,
        "sails": MARK_SAILS,
        "halo": MARK_HALO,
        "hub": list(MARK_HUB),
    }
    MARK.parent.mkdir(parents=True, exist_ok=True)
    MARK.write_text(json.dumps(mark, separators=(",", ":")))
    scale = FAVICON_MARK / MARK_SIZE
    offset = (FAVICON_SIZE - FAVICON_MARK) / 2
    shapes = "".join(f'<path d="{d}"/>' for d in MARK_PATHS)
    favicon = PUBLIC / "favicon.svg"
    favicon.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FAVICON_SIZE} {FAVICON_SIZE}">'
        f'<rect width="{FAVICON_SIZE}" height="{FAVICON_SIZE}" rx="{FAVICON_RADIUS}" fill="{INK}"/>'
        f'<g transform="translate({offset} {offset}) scale({scale})" fill="{SNOW}">{shapes}</g></svg>'
    )
    return favicon
