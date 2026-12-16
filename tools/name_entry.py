"""Guarded Latin keyboard data and both new-game default-name pairs."""
import hashlib
import struct

TABLE = 0x1C0C70
CELLS = 0x1C10B0
SPACE = 0x1C1144
FONT = 0x19710D0
KANA_CELLS = 0x1C0F80
KANA_TABLE = TABLE + 320
DELTA = 0x7FEFC340
DEFAULT = 0x893A8
FILE_DEFAULT = 0x2213B4
POINTER_WORDS = {0x66130: ('246387b0', '246387b4'),
                 0x66164: ('248487b0', '248487b4'),
                 0x221188: ('24a5c09c', '24a5c0a0')}
CONTEXTS = {0x1BE664: 0x70, 0x1BF894: 0x68, 0x660A8: 0xF4,
            0x22101C: 0x28, 0x221164: 0x28}


def replacement(original, entry, layout=()):
    if entry.get('format_version') != 1:
        raise ValueError('Unknown name-entry catalog version')
    rows = entry.get('rows')
    if (not isinstance(rows, list) or len(rows) != 5 or
            any(not isinstance(row, str) or len(row) != 16 for row in rows)):
        raise ValueError('Name keyboard requires five rows of sixteen cells')
    chars = ''.join(rows)
    if (any(not 32 <= ord(c) <= 126 or c in '\\%"' for c in chars) or
            not set('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ').issubset(chars) or
            len(set(chars)) != 76):
        raise ValueError('Name keyboard requires the guarded Latin character set')
    regions = [('source_pointer_hex', TABLE, 320), ('source_cells_hex', CELLS, 304),
               ('source_font_hex', FONT, 190), ('source_default_hex', DEFAULT, 24),
               ('source_file_default_hex', FILE_DEFAULT, 28)]
    for key, offset, size in regions:
        source = bytes.fromhex(entry[key])
        if len(source) != size or original[offset:offset+size] != source:
            raise ValueError('Name-entry source bytes or dimensions differ')
    for key, offset, size in [('source_kana_pointer_sha256', KANA_TABLE, 320),
                              ('source_kana_cells_sha256', KANA_CELLS, 304)]:
        if hashlib.sha256(original[offset:offset+size]).hexdigest() != entry[key]:
            raise ValueError('Original Katakana source differs')
    contexts = entry.get('source_contexts', [])
    if (not isinstance(contexts, list) or
            {int(e['offset'], 0): len(bytes.fromhex(e['source_hex'])) for e in contexts} != CONTEXTS or
            len(contexts) != len(CONTEXTS)):
        raise ValueError('Name-entry reader and initializer guards are required')
    for context in contexts:
        offset = int(context['offset'], 0)
        source = bytes.fromhex(context['source_hex'])
        if original[offset:offset+len(source)] != source:
            raise ValueError('Name-entry reader or initializer differs')
    actual = {int(e['offset'], 0): (e['source_hex'], e['target_hex']) for e in layout}
    if any(actual.get(offset) != words for offset, words in POINTER_WORDS.items()):
        raise ValueError('Name defaults require all three guarded Palm pointers')
    if entry.get('default_names') != ['Guria', 'Palm']:
        raise ValueError('Unsupported resident default-name layout')
    space = original[SPACE:SPACE+4]
    if space != bytes.fromhex('81400000'):
        raise ValueError('Original shared name-editor space differs')
    # The Katakana grid borrows only this immutable space from the other bank.
    kana_ptrs = struct.unpack('>80I', original[KANA_TABLE:KANA_TABLE+320])
    if any(CELLS+DELTA <= ptr < CELLS+DELTA+304 and ptr != SPACE+DELTA for ptr in kana_ptrs):
        raise ValueError('Katakana aliases a mutable Latin cell')
    available = [offset for offset in range(CELLS, CELLS+304, 4) if offset != SPACE]
    alphabet = sorted(set(chars)-{' '})
    if len(available) != len(alphabet):
        raise ValueError('Latin character allocation differs')
    addresses = {' ': SPACE}
    data = bytearray(original[CELLS:CELLS+304])
    font = original[FONT:FONT+190]
    for char, offset in zip(alphabet, available):
        encoded = font[2*(ord(char)-32):2*(ord(char)-31)]
        if len(encoded) != 2 or b'\0' in encoded or len(encoded.decode('shift_jis')) != 1:
            raise ValueError('Latin key requires one original two-byte font character')
        data[offset-CELLS:offset-CELLS+4] = encoded + b'\0\0'
        addresses[char] = offset
    pointers = b''.join(struct.pack('>I', addresses[char]+DELTA) for char in chars)
    def encode_name(name):
        return b''.join(font[2*(ord(c)-32):2*(ord(c)-31)] for c in name)
    male = (encode_name('Guria')+b'\0').ljust(12, b'\0')
    female = encode_name('Palm')+b'\0'
    defaults = (male+female).ljust(24, b'\0')
    if len(defaults) != 24 or len(male) != 12 or len(encode_name('Guria')) != 10:
        raise ValueError('Name defaults exceed resident allocation or five-glyph field')
    return [(TABLE, pointers), (CELLS, bytes(data)), (DEFAULT, defaults),
            (FILE_DEFAULT, defaults.ljust(28, b'\0'))]
