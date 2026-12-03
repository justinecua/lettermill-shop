CHARACTERS = {
    "Ntilde": [0x00D1, 0x00F1],
    "zero": [0x30], "one": [0x31], "two": [0x32], "three": [0x33], "four": [0x34],
    "five": [0x35], "six": [0x36], "seven": [0x37], "eight": [0x38], "nine": [0x39],
    "period": [0x2E], "comma": [0x2C], "exclam": [0x21], "question": [0x3F],
    "quotesingle": [0x27, 0x2019, 0x2018], "quotedbl": [0x22, 0x201C, 0x201D],
    "hyphen": [0x2D, 0x2013], "colon": [0x3A], "semicolon": [0x3B], "plus": [0x2B],
    "parenleft": [0x28], "parenright": [0x29], "slash": [0x2F],
    "star": [0x2605], "snowflake": [0x2744, 0x2A],
    **{letter: [ord(letter), ord(letter.lower())] for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"},
}
