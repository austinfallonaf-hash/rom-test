"""Guarded, in-place RGBA16 textures from the original raw directory."""
import hashlib
import struct
import zlib

from tools.indexed_graphics import TABLE, COUNT, DATA_BASE
from tools.graphics import caption_image


def tile_rgba16(image, width, height, *, unpack=False):
    if (type(width) is not int or type(height) is not int or
            width <= 0 or height <= 0 or width % 64 or height % 32 or
            len(image) != width * height * 2):
        raise ValueError('RGBA16 requires complete 64x32 tiles')
    output = bytearray(len(image))
    for by in range(height // 32):
        for bx in range(width // 64):
            block = (by * (width // 64) + bx) * 4096
            for y in range(32):
                linear = ((by * 32 + y) * width + bx * 64) * 2
                tiled = block + y * 128
                dst, src = (linear, tiled) if unpack else (tiled, linear)
                output[dst:dst+128] = image[src:src+128]
    return bytes(output)


def replacement(original, entry, image):
    rid = entry['resource_id']
    if type(rid) is not int or not 0 <= rid < COUNT:
        raise ValueError('RGBA16 resource outside original directory')
    descriptor = original[TABLE+16*rid:TABLE+16*(rid+1)]
    if len(descriptor) != 16 or descriptor.hex() != entry['source_descriptor_hex']:
        raise ValueError('RGBA16 resource descriptor differs')
    kind, width, height, palette, relative, size = struct.unpack('>HHHHII', descriptor)
    if (kind != 1 or palette != 0 or [width, height] != entry['dimensions'] or
            not width or not height or width % 64 or height % 32 or
            width * height * 2 != size):
        raise ValueError('Unexpected native RGBA16 format')
    start, end = DATA_BASE+relative, DATA_BASE+relative+size
    source = original[start:end]
    if (start < 0x101000 or end > len(original) or
            hashlib.sha256(source).hexdigest() != entry['source_blob_sha256']):
        raise ValueError('RGBA16 source pixels differ')
    for other in range(COUNT):
        if other == rid:
            continue
        raw = original[TABLE+16*other:TABLE+16*(other+1)]
        if len(raw) != 16:
            raise ValueError('Truncated native resource directory')
        _, _, _, pn, off, n = struct.unpack('>HHHHII', raw)
        a, z = DATA_BASE+off, DATA_BASE+off+pn+n
        if n and start < z and a < end:
            raise ValueError('RGBA16 resource has an alias or overlapping allocation')
    if entry.get('image_encoding') != 'zlib' or type(entry.get('clear_source')) is not bool:
        raise ValueError('RGBA16 requires zlib source and explicit clearing policy')
    try:
        decoder = zlib.decompressobj()
        image = decoder.decompress(image, size+1)
    except zlib.error as error:
        raise ValueError('Invalid RGBA16 compressed input') from error
    if (not decoder.eof or decoder.unused_data or decoder.unconsumed_tail or
            len(image) != size or hashlib.sha256(image).hexdigest() != entry['image_sha256'] or
            tile_rgba16(image, width, height) != source):
        raise ValueError('Recovered RGBA16 pixels differ')
    canvas = bytes(size) if entry['clear_source'] else image
    return [(start, tile_rgba16(caption_image(canvas, width, height, entry['captions']), width, height))]
