"""Guarded in-place CI4 atlases from the native raw-resource directory."""
import hashlib
import struct
import zlib

from tools.graphics import FONT

TABLE = 0x68C940
COUNT = 0x3F0
DATA_BASE = TABLE + 16 * COUNT


def unpack_ci4(data, width, height):
    if (width <= 0 or height <= 0 or width % 64 or height % 64 or
            len(data) * 2 != width * height):
        raise ValueError('CI4 atlas requires complete 64x64 tiles')
    output = bytearray(width * height)
    for by in range(height // 64):
        for bx in range(width // 64):
            block = (by * (width // 64) + bx) * 2048
            for y in range(64):
                dst = (by * 64 + y) * width + bx * 64
                for x in range(32):
                    value = data[block + y * 32 + x]
                    output[dst + 2*x:dst + 2*x + 2] = bytes([value >> 4, value & 15])
    return bytes(output)


def pack_ci4(pixels, width, height):
    if (width <= 0 or height <= 0 or width % 64 or height % 64 or
            len(pixels) != width * height or any(v > 15 for v in pixels)):
        raise ValueError('Invalid CI4 atlas pixels or dimensions')
    output = bytearray(len(pixels) // 2)
    for by in range(height // 64):
        for bx in range(width // 64):
            block = (by * (width // 64) + bx) * 2048
            for y in range(64):
                src = (by * 64 + y) * width + bx * 64
                for x in range(32):
                    output[block + y * 32 + x] = pixels[src + 2*x] << 4 | pixels[src + 2*x + 1]
    return bytes(output)


def caption_indices(source, width, height, captions, *, palette_entries=16):
    if type(palette_entries) is not int or palette_entries not in (16, 256):
        raise ValueError('Unsupported indexed palette size')
    if len(source) != width * height or any(v >= palette_entries for v in source):
        raise ValueError('Invalid indexed source pixels')
    output = bytearray(source)
    occupied = []
    for row in captions:
        x0, y0, x1, y1 = row['rect']
        text, scale = row['translation'], row.get('scale', 1)
        inks, shadow = row['ink_rows'], row['shadow_index']
        if (type(scale) is not int or scale not in (1, 2, 3) or not text or
                any(c not in FONT for c in text) or
                not 0 <= x0 < x1 <= width or not 0 <= y0 < y1 <= height or
                len(text)*6*scale > x1-x0 or 8*scale > y1-y0 or
                len(inks) != 7 or any(type(v) is not int or not 1 <= v < palette_entries for v in inks) or
                type(shadow) is not int or not 1 <= shadow < palette_entries):
            raise ValueError('Invalid or oversized indexed caption')
        if any(x0 < b and a < x1 and y0 < d and c < y1 for a,c,b,d in occupied):
            raise ValueError('Overlapping indexed caption rectangles')
        occupied.append((x0,y0,x1,y1))
        sample = row.get('sample_x')
        sample_y = row.get('sample_y')
        if sample is not None and (type(sample) is not int or not 0 <= sample < width or x0 <= sample < x1):
            raise ValueError('Indexed background sample must be outside its caption')
        if sample_y is not None and (type(sample_y) is not int or not 0 <= sample_y < height or y0 <= sample_y < y1 or sample is not None):
            raise ValueError('Indexed background row must be outside its caption and exclusive')
        for y in range(y0,y1):
            if sample_y is not None:
                output[y*width+x0:y*width+x1] = source[sample_y*width+x0:sample_y*width+x1]
            else:
                background = 0 if sample is None else source[y*width+sample]
                output[y*width+x0:y*width+x1] = bytes([background])*(x1-x0)
        x = x0 + (x1-x0-(len(text)*6-1)*scale)//2
        y = y0 + (y1-y0-8*scale)//2
        for dy,dx,is_shadow in [(1,1,True),(0,0,False)]:
            for index,char in enumerate(text):
                for gy,bits in enumerate(FONT[char]):
                    for gx in range(5):
                        if bits & (16 >> gx):
                            for sy in range(scale):
                                for sx in range(scale):
                                    p=(y+(gy+dy)*scale+sy)*width+x+(index*6+gx+dx)*scale+sx
                                    output[p] = shadow if is_shadow else inks[gy]
    return bytes(output)


def replacement(original, entry, image):
    rid = entry['resource_id']
    if type(rid) is not int or not 0 <= rid < COUNT:
        raise ValueError('CI4 resource outside original directory')
    descriptor = original[TABLE+16*rid:TABLE+16*(rid+1)]
    if len(descriptor) != 16 or descriptor.hex() != entry['source_descriptor_hex']:
        raise ValueError('CI4 resource descriptor differs')
    kind,width,strip_height,palette_size,relative,size = struct.unpack('>HHHHII',descriptor)
    height = 2*size//width if width else 0
    if (kind != 3 or palette_size != 32 or strip_height not in (32, 64) or
            [width,height] != entry['dimensions'] or width % 64 or height % 64 or
            width*height != size*2 or size != width*strip_height):
        raise ValueError('Unexpected native CI4 atlas format')
    start = DATA_BASE+relative
    end = start+palette_size+size
    blob = original[start:end]
    if (start < 0x101000 or end > len(original) or
            hashlib.sha256(blob).hexdigest() != entry['source_blob_sha256']):
        raise ValueError('CI4 source palette or pixels differ')
    for other in range(COUNT):
        if other == rid:
            continue
        raw = original[TABLE+16*other:TABLE+16*(other+1)]
        if len(raw) != 16:
            raise ValueError('Truncated native resource directory')
        _,_,_,pn,off,n = struct.unpack('>HHHHII',raw)
        a,z = DATA_BASE+off,DATA_BASE+off+pn+n
        if n and start < z and a < end:
            raise ValueError('CI4 resource has an alias or overlapping allocation')
    if entry.get('image_encoding') != 'zlib':
        raise ValueError('CI4 recovered input requires zlib encoding')
    try:
        decoder = zlib.decompressobj()
        image = decoder.decompress(image,size+1)
    except zlib.error as error:
        raise ValueError('Invalid CI4 compressed input') from error
    if (not decoder.eof or decoder.unused_data or decoder.unconsumed_tail or
            len(image) != size or image != blob[palette_size:] or
            hashlib.sha256(image).hexdigest() != entry['image_sha256']):
        raise ValueError('Recovered CI4 pixels differ')
    palette = struct.unpack('>16H',blob[:32])
    if palette[0] & 1 or any(not palette[v] & 1 for row in entry['captions']
                           for v in [row['shadow_index'],*row['ink_rows']] if type(v) is int and 0 <= v < 16):
        raise ValueError('CI4 caption needs transparent background and opaque ink')
    source = unpack_ci4(image,width,height)
    pixels = caption_indices(source,width,height,entry['captions'])
    return [(start+palette_size,pack_ci4(pixels,width,height))]
