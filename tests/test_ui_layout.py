import struct
import unittest
from tools.ui_layout import (BOOK_NAME_WORDS, FACILITY_SOURCE, FACILITY_START, FACILITY_TARGET,
                             HEIGHT_WEIGHT, TITLE_WORDS, TITLE_COPY_STARTS, TITLE_COPY_WORDS, require_layout, required_words)
from tools.build_story import build_story


def execute(code, start, regs, memory, calls=None):
    """Execute the straight-line MIPS integer words used by the two readers."""
    regs = dict(regs)
    calls = calls or {}
    for off in range(0, len(code), 4):
        ins = int.from_bytes(code[off:off+4], 'big')
        op, rs, rt, rd, shift, fn = ins >> 26, (ins >> 21) & 31, (ins >> 16) & 31, (ins >> 11) & 31, (ins >> 6) & 31, ins & 63
        imm = ins & 65535
        signed = imm if imm < 32768 else imm-65536
        v, t = regs.get(rs, 0), regs.get(rt, 0)
        addr = (v+signed) & 0xffffffff
        if op == 0:
            if fn == 0: regs[rd] = t << shift
            elif fn == 2: regs[rd] = t >> shift
            elif fn == 3: regs[rd] = (t if t < 0x80000000 else t-0x100000000) >> shift
            elif fn == 4: regs[rd] = t << (v & 31)
            elif fn == 6: regs[rd] = t >> (v & 31)
            elif fn == 33: regs[rd] = v+t
            elif fn == 35: regs[rd] = v-t
            elif fn == 43: regs[rd] = int(v < t)
            else: raise AssertionError(hex(ins))
        elif op == 9: regs[rt] = v+signed
        elif op == 11: regs[rt] = int(v < (signed & 0xffffffff))
        elif op == 15: regs[rt] = imm << 16
        elif op == 35: regs[rt] = int.from_bytes(bytes(memory.get(addr+i, 0) for i in range(4)), 'big')
        elif op == 33: regs[rt] = int.from_bytes(bytes(memory.get(addr+i, 0) for i in range(2)), 'big', signed=True)
        elif op == 36: regs[rt] = memory.get(addr, 0)
        elif op == 41:
            for i, value in enumerate((t & 65535).to_bytes(2, 'big')): memory[addr+i] = value
        else: raise AssertionError(hex(ins))
        regs = {r: val & 0xffffffff for r, val in regs.items()}; regs[0] = 0
        if start+off in calls: calls[start+off](regs, memory)
    return regs


class BookUiLayoutTests(unittest.TestCase):
    def caption(self, raw, target):
        fp, pointer = 0x2000, 0x3000
        memory = {pointer+i: b for i, b in enumerate(raw+b'\0')}
        for i,b in enumerate(pointer.to_bytes(4,'big')): memory[fp+0x30+i]=b
        regs=execute(FACILITY_TARGET if target else FACILITY_SOURCE,FACILITY_START,{2:len(raw),30:fp,29:0x1800,31:0x1234},memory)
        self.assertEqual(regs[29],0x1800);self.assertEqual(regs[30],fp);self.assertEqual(regs[31],0x1234)
        self.assertEqual(regs[2]&65535,int.from_bytes(bytes(memory[fp+0x34+i] for i in range(2)),'big'))
        return regs[2]

    def title(self, raw, target, start=0x10ce3c):
        # Include strlen's real delay slot and model its verified v0/v1-only
        # implementation before the straight-line width/centering block.
        source=bytes.fromhex('2462000c0c01bf080040202100402021000418400062182100601021240300a00062102300021c0000031403')
        code=bytearray(source)
        if target:
            group = TITLE_WORDS if start == 0x10ce3c else next(g for t,g in TITLE_COPY_WORDS.items() if TITLE_COPY_STARTS[t] == start)
            for p,(_,hexword) in group.items():code[p-start:p-start+4]=bytes.fromhex(hexword)
        fp,ctx=0x2000,0x3000;memory={ctx+12+i:b for i,b in enumerate(raw+b'\0')}
        # Execute around jal: the delay slot executes before strlen. strlen
        # leaves a0 and t0 untouched and returns the length in v0.
        regs=execute(code[:4],start,{3:ctx,30:fp,29:0x1800,31:0x1234},memory)
        regs=execute(code[8:12],start+8,regs,memory)
        self.assertEqual(regs[4],ctx+12)
        regs[2]=len(raw);regs[3]=ctx+12+len(raw)
        regs=execute(code[12:],start+12,regs,memory)
        self.assertEqual(regs[29],0x1800);self.assertEqual(regs[30],fp)
        return regs[2]

    def test_ascii_caption_is_centered(self):
        self.assertEqual(self.caption(b'Bot Book',True),112)
        self.assertEqual(self.caption(b'Bot Book',False),136)
        for n in range(1,17):self.assertEqual(self.caption(b'X'*n,True),160-6*n)

    def test_all_original_facility_captions_retain_positions(self):
        for s in ['スターコレクション','そうこ','ＧＢコンバート','バトシム','ロボポンずかん','そうじゅうせき','うえきばち','ベッド']:
            with self.subTest(s=s):self.assertEqual(self.caption(s.encode('shift_jis'),True),self.caption(s.encode('shift_jis'),False))

    def test_title_counts_ascii_cells(self):
        self.assertEqual(self.title(b'Bot Book',True),112)
        self.assertEqual(self.title(b'Bot Book',False),136)
        for n in range(17):self.assertEqual(self.title(b'X'*n,True),160-6*n)

    def test_japanese_title_position_stays_exact(self):
        for s in ['ロボポンファイル','ロボポンずかん','スターコレクション','ＧＢコンバート','バトルシミュレーション']:
            raw=s.encode('shift_jis');self.assertEqual(self.title(raw,True),self.title(raw,False))
        self.assertEqual(self.caption(b'',True),160)

    def test_exact_layout_required_for_each_ui_path(self):
        layout=[{'offset':hex(p),'source_hex':a,'target_hex':b} for p,(a,b) in required_words().items()]
        menu=[{'offset':hex(p)} for p in [0xfb84e,0x10d9f8,0x10da0c,0x10da7c,0x10da8c,*TITLE_COPY_STARTS]]
        menu.append({'offset':'0x1b3d82','allocation_bytes':40})
        require_layout(menu,layout)
        for omitted in range(len(layout)):
            with self.assertRaisesRegex(ValueError,'exact caption'):require_layout(menu,layout[:omitted]+layout[omitted+1:])
        bad=[dict(x) for x in layout];bad[0]['target_hex']='3c013f80'
        with self.assertRaises(ValueError):require_layout(menu,bad)

    def test_each_facility_caption_requires_centering_without_book_entry(self):
        from tools.ui_layout import FACILITY_CAPTIONS
        layout = [{'offset':hex(p),'source_hex':a,'target_hex':b}
                  for p,(a,b) in required_words().items()
                  if FACILITY_START <= p < FACILITY_START+40]
        for offset in FACILITY_CAPTIONS:
            menu = [{'offset':hex(offset)}]
            with self.subTest(offset=hex(offset)):
                require_layout(menu, layout)
                with self.assertRaisesRegex(ValueError, 'exact caption'):
                    require_layout(menu, [])
                for missing in range(len(layout)):
                    with self.assertRaises(ValueError):
                        require_layout(menu, layout[:missing]+layout[missing+1:])

    def test_each_copied_title_requires_its_own_six_guarded_words(self):
        for title, group in TITLE_COPY_WORDS.items():
            layout = [{'offset':hex(p),'source_hex':a,'target_hex':b}
                      for p,(a,b) in group.items()]
            menu = [{'offset':hex(title)}]
            with self.subTest(title=hex(title)):
                require_layout(menu, layout)
                for missing in range(len(layout)):
                    with self.assertRaises(ValueError):
                        require_layout(menu, layout[:missing]+layout[missing+1:])
                with self.assertRaises(ValueError): require_layout(menu, [])

    def test_copied_title_instructions_center_ascii_and_preserve_japanese(self):
        for start in TITLE_COPY_STARTS.values():
            for n in range(17):
                self.assertEqual(self.title(b'X'*n,True,start),160-6*n)
            for text in ['スターコレクション','ＧＢコンバート','キャラセレクト','かいしゅうや','そうこ','カラメラ']:
                raw=text.encode('shift_jis')
                self.assertEqual(self.title(raw,True,start),self.title(raw,False,start))

    def test_older_ui_does_not_require_new_layout(self):
        require_layout([{'offset':'0x221324'}],[])
        # The UI guard runs before the source ROM check, including iterators.
        with self.assertRaisesRegex(ValueError,'exact caption'):
            build_story(b'',iter([{'offset':'0xfb84e'}]),[],layout=iter([]))

    def book_name(self, raw, target):
        start = 0x109b0c
        code = bytearray(bytes.fromhex(
            '27c200380c01bf080040202100401821000310420040202100041840'
            '006218210003104000401821240400440083102300021c0000031403'))
        if target:
            for p, (_, word) in BOOK_NAME_WORDS.items():
                if start <= p < start+len(code):
                    code[p-start:p-start+4] = bytes.fromhex(word)
        fp = 0x2000
        memory = {fp+0x38+i: b for i, b in enumerate(raw+b'\0')}
        regs = execute(code[:4], start, {30:fp,29:0x1800,31:0x1234}, memory)
        regs = execute(code[8:12], start+8, regs, memory)
        self.assertEqual(regs[4],fp+0x38)
        # Verified strlen uses v0/v1 and preserves a0/t0 and saved registers.
        regs[2] = len(raw); regs[3] = fp+0x38+len(raw)
        regs = execute(code[12:], start+12, regs, memory)
        self.assertEqual((regs[29],regs[30],regs[31]),(0x1800,fp,0x1234))
        return regs[2]

    def test_book_name_reader_centers_ascii_and_preserves_shift_jis(self):
        self.assertEqual(self.book_name(b'Bakemaru',True),20)
        self.assertEqual(self.book_name(b'Bakemaru',False),44)
        for n in range(17):
            self.assertEqual(self.book_name(b'X'*n,True),(68-6*n)&0xffffffff)
        for text in ['バケまる','メルリン','モチモッチ','Ｍｅｒｌｉｎ','？？？？？？？？']:
            raw=text.encode('shift_jis')
            self.assertEqual(self.book_name(raw,True),self.book_name(raw,False))

    def test_book_literal_requires_all_name_layout_words(self):
        menu=[{'offset':'0x10da0c'}]
        layout=[{'offset':hex(p),'source_hex':a,'target_hex':b}
                for p,(a,b) in BOOK_NAME_WORDS.items()]
        require_layout(menu,layout)
        for missing in range(len(layout)):
            with self.assertRaisesRegex(ValueError,'exact caption'):
                require_layout(menu,layout[:missing]+layout[missing+1:])
        for index in range(len(layout)):
            bad=[dict(x) for x in layout];bad[index]['target_hex']=bad[index]['source_hex']
            with self.assertRaises(ValueError):require_layout(menu,bad)
        with self.assertRaisesRegex(ValueError,'exact caption'):
            build_story(b'',iter(menu),[],layout=iter([]))

    def test_current_english_book_rows_fit_the_list_panel(self):
        import json
        from pathlib import Path
        records=json.loads((Path(__file__).resolve().parents[1]/'translation/late-dialogue-text.json').read_text())['records']
        names=[r['translation'] for r in records if 2808<=r['id']<=2856]+['Bakemaru']
        self.assertEqual(len(names),50)
        scale=struct.unpack('>f',bytes.fromhex(BOOK_NAME_WORDS[0x10818C][1][4:]+'0000'))[0]
        for index,name in enumerate(names,1):
            with self.subTest(name=name):
                self.assertLessEqual(len(f'{index:02d}:{name}')*12*scale,112)

if __name__=='__main__':unittest.main()
