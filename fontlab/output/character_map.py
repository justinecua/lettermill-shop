from constants.characters import CHARACTERS


def character_map():
    cmap = {0x20: "space", 0xA0: "space"}
    for name, codes in CHARACTERS.items():
        for code in codes:
            cmap[code] = name
    return cmap
