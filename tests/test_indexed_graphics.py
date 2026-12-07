import hashlib
import struct
import unittest
import zlib
from unittest.mock import patch

from tools.graphics import replacement as replace_graphic, validate_loader
from tools.indexed_graphics import unpack_ci4, pack_ci4, caption_indices, replacement
from tools.sprite_program import EXEC_DISPATCHER


class IndexedGraphicsTests(unittest.TestCase):
    def fixture(self):
        original = bytearray(0x112000)
        descriptor = struct.pack('>HHHHII',3,128,32,32,0,4096)
        original[0x100:0x110] = descriptor
        palette = b'\0\0' + b'\xff\xff'*15
        pixels = bytes(4096)
        original[0x110000:0x111020] = palette+pixels
        row = {'rect':[0,0,128,16],'translation':'STORY GAME','scale':2,
               'ink_rows':[8]*7,'shadow_index':6}
        entry = {'format':'ci4','resource_id':0,'source_descriptor_hex':descriptor.hex(),
                 'source_blob_sha256':hashlib.sha256(palette+pixels).hexdigest(),
                 'dimensions':[128,64],'image_encoding':'zlib',
                 'image_sha256':hashlib.sha256(pixels).hexdigest(),'captions':[row]}
        return original,entry,zlib.compress(pixels)

    def directory(self):
        return patch.multiple('tools.indexed_graphics',TABLE=0x100,COUNT=2,DATA_BASE=0x110000)

    def test_native_tile_order_and_high_nibble_first(self):
        pixels=bytearray(128*128)
        for x,y,v in [(0,0,1),(1,0,2),(63,63,3),(64,0,4),(0,64,5),(127,127,6)]:
            pixels[y*128+x]=v
        packed=pack_ci4(pixels,128,128)
        self.assertEqual(packed[0],0x12)
        self.assertEqual(packed[2047],0x03)
        self.assertEqual(packed[2048],0x40)
        self.assertEqual(packed[4096],0x50)
        self.assertEqual(packed[-1],0x06)
        self.assertEqual(unpack_ci4(packed,128,128),pixels)

    def test_rejects_partial_tiles_and_out_of_palette_indices(self):
        for data,w,h in [(bytes(2047),64,64),(bytes(1024),32,64),(b'',0,64)]:
            with self.assertRaises(ValueError):unpack_ci4(data,w,h)
        for pixels,w,h in [(bytes([16])*4096,64,64),(bytes(4095),64,64),(bytes(2048),32,64)]:
            with self.assertRaises(ValueError):pack_ci4(pixels,w,h)

    def test_gradient_letters_clear_only_their_rectangle_and_keep_icons(self):
        source=bytes([9])*(64*64)
        row={'rect':[0,0,64,16],'translation':'STEREO','ink_rows':[2,3,4,5,6,7,8],'shadow_index':15}
        output=caption_indices(source,64,64,[row])
        self.assertEqual(output[16*64:],source[16*64:])
        self.assertEqual(output[:64],bytes(64))
        for gy,color in enumerate(row['ink_rows']):
            self.assertIn(color,output[(4+gy)*64:(5+gy)*64])
        self.assertIn(15,output[:16*64])

    def test_threefold_banner_matches_nearest_neighbor_including_shadow(self):
        source=bytes([9])*(64*32)
        row={'rect':[0,0,63,8],'translation':'GAME OVER',
             'ink_rows':[2,3,4,5,6,7,8],'shadow_index':1}
        small=caption_indices(source,64,32,[row])
        def triple(pixels):
            return b''.join(b''.join(bytes([v])*3 for v in pixels[y*64:(y+1)*64])*3
                            for y in range(32))
        large=dict(row,rect=[0,0,189,24],scale=3)
        self.assertEqual(caption_indices(triple(source),192,96,[large]),triple(small))
        with self.assertRaises(ValueError):
            caption_indices(bytes(192*64),192,64,[dict(large,scale=4)])

    def test_rejects_bad_captions_palette_values_and_overlap(self):
        row={'rect':[0,0,64,16],'translation':'STEREO','ink_rows':[2]*7,'shadow_index':15}
        for change in [{'translation':'stereo'},{'translation':'A'*11},{'scale':2},
                       {'scale':True},{'rect':[0,0,65,16]},{'ink_rows':[2]*6},
                       {'ink_rows':[0]*7},{'ink_rows':[16]*7},{'shadow_index':0}]:
            with self.subTest(change=change),self.assertRaises(ValueError):
                caption_indices(bytes(4096),64,64,[dict(row,**change)])
        with self.assertRaisesRegex(ValueError,'Overlapping'):
            caption_indices(bytes(4096),64,64,[row,row])

    def test_replacement_uses_exact_existing_allocation_and_keeps_directory_palette(self):
        original,entry,image=self.fixture();before=bytes(original)
        with self.directory():
            spans=replacement(original,entry,image)
            self.assertEqual(spans,replace_graphic(original,entry,image))
        self.assertEqual(len(spans),1)
        self.assertEqual(spans[0][0],0x110020)
        self.assertEqual(len(spans[0][1]),4096)
        self.assertEqual(original,before)
        self.assertNotEqual(spans[0][1],bytes(4096))

    def test_rejects_descriptor_source_and_bounded_recovery_stream_changes(self):
        original,entry,image=self.fixture()
        with self.directory():
            for change in [{'resource_id':2},{'resource_id':True},{'dimensions':[64,128]},
                           {'source_descriptor_hex':'00'*16},{'source_blob_sha256':'bad'},
                           {'image_sha256':'bad'},{'image_encoding':'raw'}]:
                with self.subTest(change=change),self.assertRaises(ValueError):
                    replacement(original,dict(entry,**change),image)
            for bad in [b'bad',image+b'trailing',zlib.compress(bytes(4097)),zlib.compress(bytes(4095))]:
                with self.assertRaises(ValueError):replacement(original,entry,bad)
            for where in [0x110000,0x110020]:
                changed=bytearray(original);changed[where]^=1
                with self.assertRaisesRegex(ValueError,'source'):replacement(changed,entry,image)

    def test_rejects_aliases_and_nontransparent_background(self):
        original,entry,image=self.fixture()
        with self.directory():
            alias=bytearray(original);alias[0x110:0x120]=original[0x100:0x110]
            with self.assertRaisesRegex(ValueError,'alias'):replacement(alias,entry,image)
            changed=bytearray(original);changed[0x110001]=1
            e=dict(entry,source_blob_sha256=hashlib.sha256(changed[0x110000:0x111020]).hexdigest())
            with self.assertRaisesRegex(ValueError,'transparent'):replacement(changed,e,image)

    def test_in_place_ci4_needs_no_dispatcher_but_mixed_programs_keep_the_guard(self):
        _,entry,_=self.fixture();output=bytearray(0x56274)
        validate_loader(output,[entry])
        with self.assertRaises(ValueError):validate_loader(output,[{'program':'copy'},entry])
        output[0x103c:0x1060]=EXEC_DISPATCHER
        output[0x56270:0x56274]=bytes.fromhex('0c00010f')
        validate_loader(output,[{'program':'copy'},entry])
