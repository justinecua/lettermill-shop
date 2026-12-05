from constants.fonts import FONTS
from constants.paths import FONT_FOLDER
from output.build_otf import build_otf
from output.build_ttf import build_ttf
from output.build_woff2 import build_woff2
from output.write_bundle_zip import write_bundle_zip
from output.write_font_zip import write_font_zip
from output.render_glyphs import render_glyphs
from output.write_brand import write_brand
from output.write_catalog import write_catalog
from output.write_logo import write_logo
from output.write_manifest import write_manifest
from output.write_preview import write_preview
from output.write_proof import write_proof


def build_fonts():
    built = []
    glyph_counts = {}
    for font in FONTS:
        folder = FONT_FOLDER / font["slug"]
        folder.mkdir(parents=True, exist_ok=True)
        shapes = render_glyphs(font)
        otf_path = build_otf(font, shapes, folder)
        ttf_path = build_ttf(font, shapes, folder)
        files = {"otf": otf_path, "ttf": ttf_path, "woff2": build_woff2(ttf_path)}
        files["zip"] = write_font_zip(font, files, folder)
        built.append((font, files))
        glyph_counts[font["slug"]] = len(shapes)
        write_preview(font, otf_path)
        print(f"{font['family']}: {len(shapes)} glyphs, proof {write_proof(font, otf_path)}")
    print(f"manifest {write_manifest(built, glyph_counts)}")
    print(f"catalog {write_catalog([font for font, _ in built])}")
    print(f"bundle {write_bundle_zip(built)}")
    print(f"logo {write_logo(built)}")
    print(f"favicon {write_brand()}")


if __name__ == "__main__":
    build_fonts()
