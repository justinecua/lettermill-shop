from constants.fonts import VENDOR, VENDOR_ID, VERSION
from constants.metrics import ASCENT, CAP, DESCENT

from .postscript_name import postscript_name

WIN_MARGIN = 60


def finish_builder(builder, font, metrics):
    builder.setupHorizontalMetrics(metrics)
    builder.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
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
    })
    builder.setupOS2(
        sTypoAscender=ASCENT,
        sTypoDescender=DESCENT,
        sTypoLineGap=0,
        usWinAscent=ASCENT + WIN_MARGIN,
        usWinDescent=-DESCENT + WIN_MARGIN,
        sxHeight=CAP,
        sCapHeight=CAP,
        fsType=0,
        achVendID=VENDOR_ID,
    )
    builder.setupPost()
