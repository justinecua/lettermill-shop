import zipfile

from constants.samples import LICENSE


def write_font_zip(font, files, folder):
    target = folder / f"{font['family'].replace(' ', '')}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files.values():
            archive.write(path, f"{font['family']}/{path.name}")
        archive.writestr(f"{font['family']}/LICENSE.txt", LICENSE.format(family=font["family"]))
    return target
