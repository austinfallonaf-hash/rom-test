import hashlib
import struct
import unittest
import zlib
from unittest.mock import patch

from tools.ci8_graphics import tile_ci8, replacement
from tools.graphics import replacement as replace_graphic, validate_loader
from tools.indexed_graphics import caption_indices


class Ci8GraphicsTests(unittest.TestCase):
    def fixture(self):
        original=bytearray(0x111200)
        descriptor=struct.pack('>HHHHII',2,128,32,512,0,4096)
        original[0x100:0x110]=descriptor
        palette=b'\0\0'+b'\xff\xff'*255
        pixels=bytes(4096)
        original[0x110000:]=palette+pixels
        row={'rect':[0,0,128,32],'translation':'READY','scale':3,
             'ink_rows':[200,201,202,203,204,205,206],'shadow_index':20}
        entry={'format':'ci8','resource_id':0,'source_descriptor_hex':descriptor.hex(),
               'source_blob_sha256':hashlib.sha256(palette+pixels).hexdigest(),
               'image_sha256':hashlib.sha256(pixels).hexdigest(),
               'dimensions':[128,32],'image_encoding':'zlib','captions':[row]}
        return original,entry,zlib.compress(pixels)

    def directory(self):
        return patch.multiple('tools.ci8_graphics',TABLE=0x100,COUNT=2,DATA_BASE=0x110000)

    def test_byte_indices_across_native_tiles_and_partial_bottom_strip(self):
        image=bytearray(128*72)
        for x,y,v in [(0,0,17),(63,63,33),(64,0,144),(0,64,211),(127,71,255)]:
            image[y*128+x]=v
        raw=tile_ci8(image,128,72)
        for offset,value in [(0,17),(4095,33),(4096,144),(8192,211),(9215,255)]:
            self.assertEqual(raw[offset],value)
        self.assertEqual(tile_ci8(raw,128,72,unpack=True),image)
        for data,w,h in [(bytes(2047),64,32),(bytes(1024),32,32),(bytes(64*7),64,7)]:
            with self.assertRaises(ValueError):tile_ci8(data,w,h)

    def test_high_palette_gradient_is_opt_in_and_preserves_outside_pixels(self):
        source=bytes([250])*(128*64)
        row={'rect':[4,4,124,36],'translation':'READY','scale':3,
             'ink_rows':[200,201,202,203,204,205,206],'shadow_index':20}
        result=caption_indices(source,128,64,[row],palette_entries=256)
        for y in range(64):
            self.assertEqual(result[y*128:y*128+4],source[y*128:y*128+4])
            self.assertEqual(result[y*128+124:(y+1)*128],source[y*128+124:(y+1)*128])
        self.assertEqual(result[:4*128],source[:4*128])
        self.assertEqual(result[36*128:],source[36*128:])
        for gy,color in enumerate(row['ink_rows']):self.assertEqual(result[(8+3*gy)*128+22],color)
        with self.assertRaises(ValueError):caption_indices(source,128,64,[row])
        for count in [True,32,255,257]:
            with self.assertRaises(ValueError):caption_indices(source,128,64,[row],palette_entries=count)

    def test_exact_in_place_pixel_span_without_palette_or_loader_change(self):
        original,entry,image=self.fixture();before=bytes(original)
        with self.directory():
            edits=replacement(original,entry,image)
            self.assertEqual(edits,replace_graphic(original,entry,image))
        self.assertEqual(original,before)
        self.assertEqual(len(edits),1)
        self.assertEqual(edits[0][0],0x110200)
        self.assertEqual(len(edits[0][1]),4096)
        self.assertIn(206,edits[0][1])
        validate_loader(b'',[entry])
        with self.assertRaises(ValueError):validate_loader(b'',[entry,{'program':'copy'}])

    def test_rejects_source_stream_metadata_and_native_format_changes(self):
        original,entry,image=self.fixture()
        with self.directory():
            for change in [{'resource_id':2},{'resource_id':True},{'dimensions':[64,64]},
                           {'source_descriptor_hex':'00'*16},{'source_blob_sha256':'bad'},
                           {'image_sha256':'bad'},{'image_encoding':'raw'}]:
                with self.subTest(change=change),self.assertRaises(ValueError):
                    replacement(original,dict(entry,**change),image)
            for raw in [b'bad',image+b'trailing',image[:-2],zlib.compress(bytes(4097)),zlib.compress(bytes(4095))]:
                with self.assertRaises(ValueError):replacement(original,entry,raw)
            for p in [0x110000,0x110200]:
                changed=bytearray(original);changed[p]^=1
                with self.assertRaisesRegex(ValueError,'source'):replacement(changed,entry,image)
            for p,v in [(0x100,3),(0x104,64),(0x106,32)]:
                changed=bytearray(original);struct.pack_into('>H',changed,p,v)
                e=dict(entry,source_descriptor_hex=changed[0x100:0x110].hex())
                with self.assertRaisesRegex(ValueError,'format'):replacement(changed,e,image)

    def test_rejects_aliases_transparent_ink_and_opaque_background(self):
        original,entry,image=self.fixture()
        with self.directory():
            alias=bytearray(original);alias[0x110:0x120]=alias[0x100:0x110]
            with self.assertRaisesRegex(ValueError,'alias'):replacement(alias,entry,image)
            for p in [0x110001,0x110000+2*200+1]:
                changed=bytearray(original);changed[p]^=1
                e=dict(entry,source_blob_sha256=hashlib.sha256(changed[0x110000:]).hexdigest())
                with self.assertRaisesRegex(ValueError,'transparent'):replacement(changed,e,image)
            row=dict(entry['captions'][0],ink_rows=[256]*7)
            with self.assertRaises(ValueError):replacement(original,dict(entry,captions=[row]),image)

    def test_128_row_opaque_book_atlas_samples_background_and_preserves_other_tiles(self):
        original,entry,_=self.fixture()
        width,height=128,128
        pixels=bytes((x//8+y//16)%200+1 for y in range(height) for x in range(width))
        raw=tile_ci8(pixels,width,height);palette=b'\xff\xff'*256
        original[0x110000:]=palette+raw
        descriptor=struct.pack('>HHHHII',2,width,height,512,0,len(raw))
        original[0x100:0x110]=descriptor
        row={'rect':[16,70,100,82],'sample_y':67,'translation':'LEGEND',
             'ink_rows':[200]*7,'shadow_index':201}
        e=dict(entry,dimensions=[width,height],source_descriptor_hex=descriptor.hex(),
               source_blob_sha256=hashlib.sha256(palette+raw).hexdigest(),
               image_sha256=hashlib.sha256(raw).hexdigest(),captions=[row])
        with self.directory():
            edits=replacement(original,e,zlib.compress(raw))
            with self.assertRaisesRegex(ValueError,'transparent'):
                replacement(original,dict(e,captions=[dict(row,sample_y=None)]),zlib.compress(raw))
        result=tile_ci8(edits[0][1],width,height,unpack=True)
        self.assertEqual(result[:70*width],pixels[:70*width])
        self.assertEqual(result[82*width:],pixels[82*width:])
        for x in range(16,100):self.assertEqual(result[70*width+x],pixels[67*width+x])
