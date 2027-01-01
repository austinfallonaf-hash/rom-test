"""Required, guarded readers for facility captions, UI titles and credit cards."""

from tools.credits_layout import (BASE as CREDITS_BASE, CARDS as CREDIT_CARDS,
                                  STRIDE as CREDIT_STRIDE, WORDS as CREDIT_WORDS,
                                  field_size as credit_field_size)

FACILITY_CAPTIONS = (0xFB78E, 0xFB7BE, 0xFB7EE, 0xFB81E, 0xFB84E, 0xFB87E, 0xFB8AE, 0xFB8DE)

HEIGHT_WEIGHT = (0x1085DC, 0x1086D0, 0x108C78, 0x108D54, 0x109058, 0x109134)

# Keep the existing ten-word caption position block. For a leading Shift-JIS
# byte retain strlen//2; for ASCII use strlen. Both paths subtract cells*6.
FACILITY_START = 0xE081C
FACILITY_SOURCE = bytes.fromhex('00401821000310420040202100041840006218210003104000401821240400a000831023a7c20034')
FACILITY_TARGET = bytes.fromhex('8fc3003090630000000319c200621006000218400062182100031840240400a000831023a7c20034')

# The title renderer uses bytes*3. Double the byte count for an ASCII heading
# before that multiplication; retain its exact Japanese path and sign extension.
# strlen uses only a0/v0/v1, so its delay slot can preserve the first byte in t0.
TITLE_WORDS = {
    0x10CE3C: ('2462000c', '2464000c'),
    0x10CE44: ('00402021', '90880000'),
    0x10CE48: ('00402021', '2d040080'),
    0x10CE4C: ('00041840', '00821004'),
    0x10CE50: ('00621821', '00021840'),
    0x10CE54: ('00601021', '00621021'),
}

# The special Book name uses a copied name reader with the same byte-count
# assumption. Give ASCII one cell per byte; preserve original Shift-JIS names.
BOOK_NAME_WORDS = {
    0x109B0C: ('27c20038', '27c40038'),
    0x109B14: ('00402021', '90880000'),
    0x109B18: ('00401821', '2d030080'),
    0x109B1C: ('00031042', '00621004'),
    0x109B20: ('00402021', '00021042'),
    0x109B24: ('00041840', '00021840'),
    # All list rows share a scale, so populated and empty indexes stay aligned.
    # Longest English row: 14 cells * 12 pixels * .625 = 105 pixels.
    0x10818C: ('3c013f80', '3c013f20'),
    0x108238: ('3c013f80', '3c013f20'),
    # The separate fixed-position special name fits its right-hand panel.
    0x108C0C: ('3c013f80', '3c013f40'),
}


# These linked modules use the same title reader and strlen implementation.
# Each address is guarded against the original ROM before any word is changed.
TITLE_COPY_STARTS = {0x99C20: 0x99B40, 0x20BF1C: 0x207CA8,
                     0x228188: 0x2262CC, 0x1CD470: 0x1C83CC,
                     0x1414A8: 0x13E688, 0x1D2320: 0x1D10F0}
TITLE_COPY_WORDS = {
    title: {start + p - 0x10CE3C: words for p, words in TITLE_WORDS.items()}
    for title, start in TITLE_COPY_STARTS.items()
}


def required_words():
    words = {p: ('3c013f80', '3c013f40') for p in HEIGHT_WEIGHT}
    for i in range(0, len(FACILITY_SOURCE), 4):
        source, target = FACILITY_SOURCE[i:i+4], FACILITY_TARGET[i:i+4]
        if source != target:
            words[FACILITY_START+i] = (source.hex(), target.hex())
    words.update(TITLE_WORDS)
    words.update(BOOK_NAME_WORDS)
    for group in TITLE_COPY_WORDS.values():
        words.update(group)
    words.update(CREDIT_WORDS)
    return words


def require_layout(menu, layout):
    menu = {int(e['offset'], 0): e for e in menu}
    needed = set()
    if any(offset in menu for offset in FACILITY_CAPTIONS):
        needed.update(p for p in required_words() if FACILITY_START <= p < FACILITY_START+40)
    if 0x10D9F8 in menu:
        needed.update(TITLE_WORDS)
    if 0x10DA0C in menu:
        needed.update(BOOK_NAME_WORDS)
    for title, group in TITLE_COPY_WORDS.items():
        if title in menu:
            needed.update(group)
    for offset, entry in menu.items():
        if CREDITS_BASE <= offset < CREDITS_BASE+CREDIT_CARDS*CREDIT_STRIDE:
            size = credit_field_size(offset)
            if size is None or entry.get('allocation_bytes') != size:
                raise ValueError('Credit text requires its exact fixed-field allocation')
            needed.update(CREDIT_WORDS)
    if 0x10DA7C in menu:
        needed.update(HEIGHT_WEIGHT[::2])
    if 0x10DA8C in menu:
        needed.update(HEIGHT_WEIGHT[1::2])
    actual = {int(e['offset'], 0): (e['source_hex'], e['target_hex']) for e in layout}
    if any(actual.get(p) != required_words()[p] for p in needed):
        raise ValueError('Translated UI requires its exact caption centering and measurement layout')
