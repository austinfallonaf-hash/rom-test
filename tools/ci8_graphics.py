"""Guarded in-place CI8 captions in verified banner and book-label formats."""
import hashlib
import struct
import zlib

from tools.indexed_graphics import TABLE, COUNT, DATA_BASE, caption_indices


def tile_ci8(image, width, height, *, unpack=False):
    if (type(width) is not int or type(height) is not int or
            width <= 0 or height <= 0 or width % 64 or height % 8 or
            len(image) != width * height):
        raise ValueError('CI8 requires complete 64-column, 8-row texture units')
    output = bytearray(len(image))
    for yy in range(0, height, 64):
        tile_height = min(64, height-yy)
        for bx in range(width // 64):
            block = yy*width + bx*64*tile_height
            for y in range(tile_height):
                linear, tiled = (yy+y)*width+bx*64, block+y*64
                dst, src = (linear, tiled) if unpack else (tiled, linear)
                output[dst:dst+64] = image[src:src+64]
    return bytes(output)


def replacement(original, entry, image):
    rid = entry['resource_id']
    if type(rid) is not int or not 0 <= rid < COUNT:
        raise ValueError('CI8 resource outside original directory')
    descriptor = original[TABLE+16*rid:TABLE+16*(rid+1)]
    if len(descriptor) != 16 or descriptor.hex() != entry['source_descriptor_hex']:
        raise ValueError('CI8 resource descriptor differs')
    kind, width, strip_height, palette_size, relative, size = struct.unpack('>HHHHII', descriptor)
    if (kind != 2 or palette_size != 512 or strip_height not in (32,128) or
            [width, strip_height] != entry['dimensions'] or not width or width % 64 or
            size != width*strip_height):
        raise ValueError('Unexpected native CI8 banner format')
    start, end = DATA_BASE+relative, DATA_BASE+relative+palette_size+size
    blob = original[start:end]
    if (start < 0x101000 or end > len(original) or
            hashlib.sha256(blob).hexdigest() != entry['source_blob_sha256']):
        raise ValueError('CI8 source palette or pixels differ')
    for other in range(COUNT):
        if other == rid:
            continue
        raw = original[TABLE+16*other:TABLE+16*(other+1)]
        if len(raw) != 16:
            raise ValueError('Truncated native resource directory')
        _, _, _, pn, off, n = struct.unpack('>HHHHII', raw)
        a, z = DATA_BASE+off, DATA_BASE+off+pn+n
        if n and start < z and a < end:
            raise ValueError('CI8 resource has an alias or overlapping allocation')
    if entry.get('image_encoding') != 'zlib':
        raise ValueError('CI8 recovered input requires zlib encoding')
    try:
        decoder = zlib.decompressobj()
        image = decoder.decompress(image, size+1)
    except zlib.error as error:
        raise ValueError('Invalid CI8 compressed input') from error
    if (not decoder.eof or decoder.unused_data or decoder.unconsumed_tail or
            len(image) != size or image != blob[palette_size:] or
            hashlib.sha256(image).hexdigest() != entry['image_sha256']):
        raise ValueError('Recovered CI8 pixels differ')
    source = tile_ci8(image, width, strip_height, unpack=True)
    pixels = caption_indices(source, width, strip_height, entry['captions'], palette_entries=256)
    palette = struct.unpack('>256H', blob[:512])
    needs_zero = any(row.get('sample_x') is None and row.get('sample_y') is None for row in entry['captions'])
    if (needs_zero and palette[0] & 1) or any(not palette[v] & 1 for row in entry['captions']
                           for v in [row['shadow_index'], *row['ink_rows']]):
        raise ValueError('CI8 caption needs transparent background and opaque ink')
    return [(start+512, tile_ci8(pixels, width, strip_height))]
