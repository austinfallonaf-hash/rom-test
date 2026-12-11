import hashlib
import struct
import unittest
import zlib
from unittest.mock import patch

from tools.graphics import replacement as replace_graphic, validate_loader, caption_image
from tools.raw_graphics import replacement, tile_rgba16


class RawGraphicsTests(unittest.TestCase):
    def fixture(self):
        image = bytes.fromhex('1085') * (128 * 64)
        raw = tile_rgba16(image, 128, 64)
        descriptor = struct.pack('>HHHHII', 1, 128, 64, 0, 0, len(raw))
        original = bytearray(0x114000)
        original[0x100:0x110] = descriptor
        original[0x110000:] = raw
        entry = {'format':'rgba16', 'resource_id':0, 'source_descriptor_hex':descriptor.hex(),
                 'source_blob_sha256':hashlib.sha256(raw).hexdigest(),
                 'image_sha256':hashlib.sha256(image).hexdigest(), 'dimensions':[128,64],
                 'image_encoding':'zlib', 'clear_source':True,
                 'captions':[{'rect':[2,2,62,13], 'sample_x':1, 'translation':'TITLE',
                              'ink_hex':'ffff', 'shadow_hex':'0001'}]}
        return original, entry, zlib.compress(image)

    def directory(self):
        return patch.multiple('tools.raw_graphics', TABLE=0x100, COUNT=2, DATA_BASE=0x110000)

    def test_native_64_by_32_tile_order_and_round_trip(self):
        image = bytearray(128*64*2)
        for x,y,v in [(0,0,0x1235),(63,31,0x4567),(64,0,0x89ab),
                      (0,32,0xcdef),(127,63,0xffff)]:
            struct.pack_into('>H', image, 2*(y*128+x), v)
        raw = tile_rgba16(image,128,64)
        for p,v in [(0,0x1235),(4094,0x4567),(4096,0x89ab),(8192,0xcdef),(16382,0xffff)]:
            self.assertEqual(struct.unpack_from('>H',raw,p)[0],v)
        self.assertEqual(tile_rgba16(raw,128,64,unpack=True),image)
        for data,w,h in [(bytes(4095),64,32),(bytes(2048),32,32),(b'',0,32)]:
            with self.assertRaises(ValueError):tile_rgba16(data,w,h)

    def test_explicit_clear_or_preserve_policy_and_in_place_dispatch(self):
        original,entry,image = self.fixture()
        before=bytes(original)
        with self.directory():
            edits=replacement(original,entry,image)
            self.assertEqual(edits,replace_graphic(original,entry,image))
            keep=replacement(original,dict(entry,clear_source=False),image)
        self.assertEqual(original,before)
        self.assertEqual(len(edits),1)
        self.assertEqual(edits[0][0],0x110000)
        self.assertEqual(len(edits[0][1]),16384)
        cleared=tile_rgba16(edits[0][1],128,64,unpack=True)
        preserved=tile_rgba16(keep[0][1],128,64,unpack=True)
        self.assertEqual(cleared[32*128*2:],bytes(32*128*2))
        self.assertEqual(preserved[32*128*2:],bytes.fromhex('1085')*(32*128))
        validate_loader(b'',[entry])
        with self.assertRaises(ValueError):validate_loader(b'',[entry,{'program':'copy'}])

    def test_rejects_mismatched_source_metadata_streams_and_aliases(self):
        original,entry,image=self.fixture()
        with self.directory():
            for change in [{'resource_id':2},{'resource_id':True},{'source_descriptor_hex':'00'*16},
                           {'source_blob_sha256':'bad'},{'image_sha256':'bad'},
                           {'dimensions':[64,128]},{'image_encoding':'raw'},{'clear_source':1}]:
                with self.subTest(change=change),self.assertRaises(ValueError):
                    replacement(original,dict(entry,**change),image)
            for raw in [b'bad',image+b'trailing',image[:-2],zlib.compress(bytes(16385)),
                        zlib.compress(bytes.fromhex('1087')*(128*64))]:
                with self.assertRaises(ValueError):replacement(original,entry,raw)
            changed=bytearray(original);changed[0x110000]^=1
            with self.assertRaisesRegex(ValueError,'source'):replacement(changed,entry,image)
            alias=bytearray(original);alias[0x110:0x120]=alias[0x100:0x110]
            with self.assertRaisesRegex(ValueError,'alias'):replacement(alias,entry,image)

    def test_rejects_palette_kind_and_size_even_with_matching_descriptor(self):
        original,entry,image=self.fixture()
        for word,value in [(0,3),(2,96),(4,48),(6,32),(12,16382)]:
            changed=bytearray(original)
            struct.pack_into('>I' if word==12 else '>H',changed,0x100+word,value)
            e=dict(entry,source_descriptor_hex=changed[0x100:0x110].hex())
            with self.directory(),self.subTest(word=word),self.assertRaises(ValueError):
                replacement(changed,e,image)

    def test_fivefold_title_is_nearest_neighbor_including_shadow_and_alpha(self):
        row={'rect':[0,0,35,8],'sample_x':36,'translation':'ROBO',
             'ink_hex':'ffc1','shadow_hex':'8001'}
        small=caption_image(bytes(64*32*2),64,32,[row])
        expected=b''.join(b''.join(small[(y*64+x)*2:(y*64+x+1)*2]*5
                                   for x in range(64))*5 for y in range(32))
        large=dict(row,rect=[0,0,175,40],sample_x=180,scale=5)
        self.assertEqual(caption_image(bytes(320*160*2),320,160,[large]),expected)
        for scale in [3,4,6,True]:
            with self.assertRaises(ValueError):
                caption_image(bytes(320*160*2),320,160,[dict(large,scale=scale)])
