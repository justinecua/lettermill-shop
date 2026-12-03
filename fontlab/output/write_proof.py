from constants.paths import PROOFS
from constants.samples import PROOF_LINES

from .text_path import text_path

LINE_HEIGHT = 1250
MARGIN = 60


def write_proof(font, otf_path):
    PROOFS.mkdir(parents=True, exist_ok=True)
    lines = [text_path(otf_path, line) for line in PROOF_LINES]
    rows = "".join(
        f'<path transform="translate({MARGIN} {index * LINE_HEIGHT})" d="{line["d"]}"/>'
        for index, line in enumerate(lines)
    )
    width = max(line["width"] for line in lines) + 2 * MARGIN
    height = len(lines) * LINE_HEIGHT
    target = PROOFS / f"{font['slug']}.svg"
    target.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -100 {width} {height + 100}">'
        f'<rect x="0" y="-100" width="{width}" height="{height + 200}" fill="#fff"/>'
        f'<g fill="#b3121d">{rows}</g></svg>'
    )
    return target
