import zipfile

from constants.fonts import VENDOR
from constants.paths import BUNDLE_FOLDER
from constants.samples import BUNDLE_LICENSE, BUNDLE_README

BUNDLE_KINDS = ["otf", "ttf", "woff2"]


def write_bundle_zip(built):
    BUNDLE_FOLDER.mkdir(parents=True, exist_ok=True)
    top = f"{VENDOR} Font Bundle"
    target = BUNDLE_FOLDER / f"{VENDOR}-Font-Bundle.zip"
    count = len(built)
    listing = "\n".join(f"  {font['family']} - {font['description']}" for font, _ in built)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(f"{top}/README.txt", BUNDLE_README.format(vendor=VENDOR, count=count, fonts=listing))
        archive.writestr(f"{top}/LICENSE.txt", BUNDLE_LICENSE.format(vendor=VENDOR, count=count))
        for font, files in built:
            for kind in BUNDLE_KINDS:
                archive.write(files[kind], f"{top}/{font['family']}/{files[kind].name}")
    return target
