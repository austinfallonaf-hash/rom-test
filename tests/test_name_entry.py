import hashlib
import json
import struct
import unittest
from pathlib import Path
from unittest.mock import patch
from tools.name_entry import replacement, TABLE, CELLS, SPACE, FONT, KANA_TABLE, KANA_CELLS, DEFAULT, FILE_DEFAULT, DELTA, POINTER_WORDS


class NameEntryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.entry = json.loads((Path(__file__).resolve().parents[1]/'translation/name-entry-keyboard.json').read_text())
        data = bytearray(FONT+190)
        for key, offset in [('source_pointer_hex',TABLE), ('source_cells_hex',CELLS),
                            ('source_font_hex',FONT), ('source_default_hex',DEFAULT),
                            ('source_file_default_hex',FILE_DEFAULT),
                            ('source_kana_pointer_hex',KANA_TABLE), ('source_kana_cells_hex',KANA_CELLS)]:
            source = bytes.fromhex(cls.entry[key]); data[offset:offset+len(source)] = source
        for context in cls.entry['source_contexts']:
            offset=int(context['offset'],0);source=bytes.fromhex(context['source_hex']);data[offset:offset+len(source)]=source
        cls.original=bytes(data)
        cls.layout=[{'offset':hex(p),'source_hex':s,'target_hex':t} for p,(s,t) in POINTER_WORDS.items()]

    def test_every_grid_cell_decodes_to_requested_latin_glyph_and_kana_stays_exact(self):
        output=bytearray(self.original)
        edits=replacement(self.original,self.entry,self.layout)
        self.assertEqual([p for p,_ in edits],[TABLE,CELLS,DEFAULT,FILE_DEFAULT])
        for p,data in edits:output[p:p+len(data)]=data
        decoded=[]
        inverse={self.original[FONT+2*i:FONT+2*i+2]:chr(i+32) for i in range(95)}
        for ptr in struct.unpack_from('>80I',output,TABLE):
            pos=ptr-DELTA;self.assertTrue(CELLS<=pos<CELLS+304);self.assertEqual(pos%4,0)
            self.assertEqual(output[pos+2:pos+4],b'\0\0');decoded.append(inverse[bytes(output[pos:pos+2])])
        self.assertEqual(''.join(decoded),''.join(self.entry['rows']))
        self.assertEqual(output[KANA_TABLE:KANA_TABLE+320],self.original[KANA_TABLE:KANA_TABLE+320])
        self.assertEqual(output[KANA_CELLS:KANA_CELLS+304],self.original[KANA_CELLS:KANA_CELLS+304])
        self.assertEqual(output[SPACE:SPACE+4],bytes.fromhex('81400000'))

    def test_defaults_are_five_or_fewer_two_byte_glyphs_with_terminators_and_correct_palm_offset(self):
        defaults=dict(replacement(self.original,self.entry,self.layout))[DEFAULT]
        self.assertEqual(len(defaults),24)
        self.assertEqual(defaults[:10],'Ｇｕｒｉａ'.encode('shift_jis'))
        self.assertEqual(defaults[10:12],b'\0\0')
        self.assertEqual(defaults[12:20],'Ｐａｌｍ'.encode('shift_jis'))
        self.assertEqual(defaults[20:],b'\0'*4)
        file_defaults=dict(replacement(self.original,self.entry,self.layout))[FILE_DEFAULT]
        self.assertEqual(file_defaults,defaults+b'\0'*4)

    def test_rejects_changed_sources_reader_code_and_missing_pointer_guards(self):
        for offset in [TABLE,CELLS,FONT,DEFAULT,KANA_TABLE,KANA_CELLS,0x660A8,FILE_DEFAULT,0x22101C,0x221164]:
            with self.subTest(offset=offset):
                data=bytearray(self.original);data[offset]^=1
                with self.assertRaises(ValueError):replacement(data,self.entry,self.layout)
        for layout in [[],self.layout[:1],self.layout[:2],[dict(x,target_hex='00000000') for x in self.layout]]:
            with self.assertRaises(ValueError):replacement(self.original,self.entry,layout)

    def test_rejects_wrong_shapes_unsupported_characters_and_incomplete_alphabet(self):
        for rows in [self.entry['rows'][:4], ['X'*17]+self.entry['rows'][1:],
                     [self.entry['rows'][0].replace('A','%')]+self.entry['rows'][1:],
                     [self.entry['rows'][0].replace('A','B')]+self.entry['rows'][1:]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                replacement(self.original,dict(self.entry,rows=rows),self.layout)
        with self.assertRaises(ValueError):replacement(self.original,dict(self.entry,default_names=['TooLong','Palm']),self.layout)

    def test_rejects_a_katakana_pointer_that_aliases_mutable_latin_data(self):
        data=bytearray(self.original);struct.pack_into('>I',data,KANA_TABLE,CELLS+DELTA)
        entry=dict(self.entry,source_kana_pointer_sha256=hashlib.sha256(data[KANA_TABLE:KANA_TABLE+320]).hexdigest())
        with self.assertRaisesRegex(ValueError,'aliases'):replacement(data,entry,self.layout)

    def test_builder_rejects_menu_overlap_with_keyboard_data(self):
        from tools.build_story import build_story
        menu=[{'offset':hex(CELLS),'source':self.original[CELLS:CELLS+2].decode('shift_jis'),'translation':'A'}]
        with patch('tools.build_story.records',return_value=[]), \
             patch('tools.build_patch.EXPECTED_SHA256',hashlib.sha256(self.original).hexdigest()), \
             patch('tools.build_story.repair6102',side_effect=lambda r:r), \
             patch('tools.build_patch.repair6102',side_effect=lambda r:r):
            with self.assertRaisesRegex(ValueError,'Name-entry data overlaps'):
                build_story(self.original,menu,[],layout=self.layout,keyboard=self.entry,update_checksum=True)
