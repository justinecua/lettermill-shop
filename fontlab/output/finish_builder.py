from fontTools.ttLib import newTable

from constants.fonts import VENDOR, VENDOR_ID, VERSION
from constants.metrics import ASCENT, CAP, DESCENT, X_HEIGHT

from .postscript_name import postscript_name

WIN_MARGIN = 60
REGULAR = 1 << 6
USE_TYPO_METRICS = 1 << 7
SMOOTH_ALL_SIZES = 0x000F
MONO_PROPORTION = 9


def finish_builder(builder, font, metrics, shapes):
    inset = font["inset"]
    bounds = [path.bounds for path, _ in shapes.values() if path.bounds != (0, 0, 0, 0)]
    win_ascent = max(ASCENT + WIN_MARGIN, round(max(top for _, _, _, top in bounds)) + 1)
    win_descent = max(-DESCENT + WIN_MARGIN, round(-min(bottom for _, bottom, _, _ in bounds)) + 1)
    x_height = round(2 * inset + X_HEIGHT * (CAP - 2 * inset) / CAP)
    builder.setupHorizontalMetrics(metrics)
    builder.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    builder.setupNameTable({
        "copyright": f"Copyright 2026 {VENDOR}",
        "familyName": font["family"],
        "styleName": "Regular",
        "uniqueFontIdentifier": f"{VENDOR}: {font['family']}: {VERSION}",
        "fullName": f"{font['family']} Regular",
        "version": f"Version {VERSION}",
        "psName": postscript_name(font),
        "manufacturer": VENDOR,
        "description": font["description"],
        "licenseDescription": f"Licensed to buyers of {font['family']} from {VENDOR}. See LICENSE.txt.",
        "typographicFamily": font["family"],
        "typographicSubfamily": "Regular",
    })
    builder.setupOS2(
        version=4,
        usWeightClass=400,
        usWidthClass=5,
        fsSelection=REGULAR | USE_TYPO_METRICS,
        sTypoAscender=ASCENT,
        sTypoDescender=DESCENT,
        sTypoLineGap=0,
        usWinAscent=win_ascent,
        usWinDescent=win_descent,
        sxHeight=x_height,
        sCapHeight=CAP,
        usDefaultChar=0,
        usBreakChar=0x20,
        usMaxContext=1,
        fsType=0,
        achVendID=VENDOR_ID,
    )
    os2 = builder.font["OS/2"]
    os2.recalcUnicodeRanges(builder.font)
    os2.recalcCodePageRanges(builder.font)
    os2.recalcAvgCharWidth(builder.font)
    if font.get("mono"):
        os2.panose.bProportion = MONO_PROPORTION
    builder.setupPost(isFixedPitch=1 if font.get("mono") else 0, underlinePosition=-150, underlineThickness=50)
    builder.font["head"].macStyle = 0
    if "glyf" in builder.font:
        gasp = newTable("gasp")
        gasp.gaspRange = {0xFFFF: SMOOTH_ALL_SIZES}
        builder.font["gasp"] = gasp
