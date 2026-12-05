from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PRIVATE = ROOT / "backend" / "private"
FONT_FOLDER = PRIVATE / "fonts"
BUNDLE_FOLDER = PRIVATE / "bundle"
PUBLIC = ROOT / "frontend" / "public"
PREVIEWS = PUBLIC / "previews"
PROOFS = ROOT / "fontlab" / "proofs"
CATALOG = ROOT / "frontend" / "src" / "constants" / "catalog.json"
MARK = ROOT / "frontend" / "src" / "constants" / "mark.json"
