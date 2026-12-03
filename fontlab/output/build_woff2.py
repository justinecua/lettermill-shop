from fontTools.ttLib import TTFont


def build_woff2(ttf_path):
    font = TTFont(ttf_path)
    font.flavor = "woff2"
    target = ttf_path.with_suffix(".woff2")
    font.save(target)
    return target
