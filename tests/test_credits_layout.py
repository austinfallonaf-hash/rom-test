import unittest

from tools.credits_layout import BASE, BLOCKS, STRIDE, WORDS
from tools.ui_layout import require_layout
from tests.test_ui_layout import execute


class CreditLayoutTests(unittest.TestCase):
    def width(self, name, raw, target=True, card=0, row=0):
        start, call, source, replacement = BLOCKS[name]
        code = replacement if target else source
        fp = 0x2000
        pointer = BASE+0x7FF0E8D0+card*STRIDE+(2 if name == 'role' else 42+32*row)
        memory = {pointer+i: b for i, b in enumerate(raw+b'\0')}
        for address, value in [(fp+0x12, card), (fp+0x1C, row)]:
            memory.update({address+i: b for i, b in enumerate(value.to_bytes(2, 'big'))})
        regs = execute(code[:call-start], start, {30:fp, 29:0x1800, 19:100}, memory)
        # Execute strlen's delay slot first; its original implementation only
        # changes v0/v1, leaving the first-byte classification in t0 intact.
        regs = execute(code[call-start+4:call-start+8], call+4, regs, memory)
        self.assertEqual(regs[4], pointer)
        regs[2], regs[3] = len(raw), pointer+len(raw)
        regs = execute(code[call-start+8:], call+8, regs, memory)
        self.assertEqual(regs[30], fp)
        self.assertEqual(regs[29], 0x1800)
        width = regs[3] if name == 'compare_name' else int.from_bytes(bytes(memory[fp+0x1E+i] for i in range(2)), 'big')
        if name == 'compare_name':
            self.assertEqual(regs[2], int(width > 100))
        return width

    def test_ascii_width_includes_full_cells_and_name_indent(self):
        for name in BLOCKS:
            for card, row in [(0,0), (1,7), (22,15)]:
                for size in range(40 if name == 'role' else 32):
                    with self.subTest(name=name, card=card, row=row, size=size):
                        self.assertEqual(self.width(name, b'X'*size, card=card, row=row),
                                         12*size+(0 if name == 'role' else 15))

    def test_japanese_and_intentional_spacers_retain_original_width(self):
        for name in BLOCKS:
            for text in ['エグゼクティブ　プロデューサー', 'えんどう　ひでとし', '　　わけ　まさのり', '　'*9, '　']:
                raw = text.encode('shift_jis')
                self.assertEqual(self.width(name, raw), self.width(name, raw, False))

    def test_existing_strlen_calls_and_block_sizes_stay_exact(self):
        for start, call, source, target in BLOCKS.values():
            self.assertEqual(len(source), len(target))
            self.assertEqual(source[call-start:call-start+4], bytes.fromhex('0c01bf08'))
            self.assertEqual(target[call-start:call-start+4], source[call-start:call-start+4])

    def test_credit_fields_require_exact_allocations_and_all_width_guards(self):
        layout = [dict(offset=hex(p), source_hex=a, target_hex=b) for p,(a,b) in WORDS.items()]
        for offset, size in [(BASE+2,40), (BASE+42,32), (BASE+22*STRIDE+42+15*32,32)]:
            entry = dict(offset=hex(offset), allocation_bytes=size)
            require_layout([entry], layout)
            for missing in range(len(layout)):
                with self.assertRaises(ValueError):
                    require_layout([entry], layout[:missing]+layout[missing+1:])
            for invalid in [size-1, size+1, None]:
                with self.assertRaises(ValueError):
                    require_layout([dict(entry, allocation_bytes=invalid)], layout)
        with self.assertRaises(ValueError):
            require_layout([dict(offset=hex(BASE+3), allocation_bytes=40)], layout)
