import hashlib
import unittest
from unittest.mock import patch
from tools.build_patch import build, validate_text


class PatchTests(unittest.TestCase):
    def setUp(self):
        self.offset = 0x101020
        self.source = 'いいえ'
        self.rom = bytes(self.offset) + self.source.encode('shift_jis') + b'\0TAIL'
        self.entry = {'offset': hex(self.offset), 'source': self.source, 'translation': 'No'}
        self.guard = patch('tools.build_patch.EXPECTED_SHA256', hashlib.sha256(self.rom).hexdigest())
        self.guard.start()
        self.addCleanup(self.guard.stop)

    def test_patch_changes_only_budget_and_roundtrips_ips(self):
        result, ips = build(self.rom, [self.entry])
        self.assertEqual(len(result), len(self.rom))
        self.assertEqual(result[:self.offset], self.rom[:self.offset])
        self.assertEqual(result[self.offset:], b'No\0\0\0\0\0TAIL')
        replay = bytearray(self.rom)
        i = 5
        while ips[i:i+3] != b'EOF':
            offset = int.from_bytes(ips[i:i+3], 'big')
            size = int.from_bytes(ips[i+3:i+5], 'big')
            replay[offset:offset+size] = ips[i+5:i+5+size]
            i += 5 + size
        self.assertEqual(bytes(replay), result)

    def test_rejects_wrong_rom(self):
        with self.assertRaises(ValueError):
            build(self.rom + b'X', [self.entry])

    def test_rejects_wrong_source(self):
        with self.assertRaises(ValueError):
            build(self.rom, [dict(self.entry, source='はい')])

    def test_rejects_long_translation(self):
        with self.assertRaises(ValueError):
            build(self.rom, [dict(self.entry, translation='Too long for this slot')])

    def test_rejects_overlaps(self):
        with self.assertRaises(ValueError):
            build(self.rom, [self.entry, self.entry])

    def padded_field(self, padding=b'\0'*9):
        rom = bytes(self.offset) + self.source.encode('shift_jis') + b'\0' + padding + b'TAIL'
        return rom, dict(self.entry, allocation_bytes=16, translation='Full English')

    def test_explicit_field_uses_only_verified_zero_padding(self):
        rom, entry = self.padded_field()
        with patch('tools.build_patch.EXPECTED_SHA256', hashlib.sha256(rom).hexdigest()):
            result, _ = build(rom, [entry])
        self.assertEqual(result[:self.offset], rom[:self.offset])
        self.assertEqual(result[self.offset:], b'Full English\0\0\0\0TAIL')

    def test_explicit_field_rejects_nonzero_padding_and_truncation(self):
        for padding in [b'\0'*8+b'X', b'\0'*2]:
            rom, entry = self.padded_field(padding)
            with self.subTest(padding=padding), patch('tools.build_patch.EXPECTED_SHA256', hashlib.sha256(rom).hexdigest()):
                with self.assertRaisesRegex(ValueError, 'Original bytes'):
                    build(rom, [entry])

    def test_explicit_field_rejects_invalid_budget_and_full_span_overlap(self):
        rom, entry = self.padded_field()
        with patch('tools.build_patch.EXPECTED_SHA256', hashlib.sha256(rom).hexdigest()):
            for size in [True, '16', 6, -1, 65536]:
                with self.subTest(size=size), self.assertRaises(ValueError):
                    build(rom, [dict(entry, allocation_bytes=size)])
            second = dict(offset=hex(self.offset+12), source='', translation='X', allocation_bytes=2)
            with self.assertRaisesRegex(ValueError, 'Overlapping'):
                build(rom, [entry, second])

    def test_explicit_field_padding_participates_in_layout_overlap_checks(self):
        from tools.build_story import build_story
        rom, entry = self.padded_field()
        layout = [dict(offset=hex(self.offset+12), source_hex='00000000', target_hex='00000001')]
        with patch('tools.build_patch.EXPECTED_SHA256', hashlib.sha256(rom).hexdigest()), patch('tools.build_story.records', return_value=[]):
            with self.assertRaisesRegex(ValueError, 'overlaps'):
                build_story(rom, [entry], [], layout=layout)

    def test_long_decimal_timer_keeps_observed_field_widths(self):
        timer = dict(source='タイム%2ld:%02ld', translation='Time%2ld:%02ld',
                     format_cells=[2, 2], max_cells=9)
        validate_text(timer)
        with self.assertRaises(ValueError):
            validate_text(dict(timer, max_cells=8))

    def test_long_decimal_requires_exact_modifiers_and_padding(self):
        for text in ['Time%2d:%02ld', 'Time%2ld:%02d', 'Time%2ld:%2ld']:
            with self.subTest(text=text), self.assertRaises(ValueError):
                validate_text(dict(source='タイム%2ld:%02ld', translation=text))

    def test_long_decimal_default_covers_signed_32_bit_output(self):
        entry = dict(source='%ld', translation='%ld', max_cells=11)
        validate_text(entry)
        with self.assertRaises(ValueError):
            validate_text(dict(entry, max_cells=10))

    def test_rejects_other_length_modifiers(self):
        for spec in ['%lld', '%ls', '%lf', '%Ld', '%2lu', '%hd']:
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                validate_text(dict(source=spec, translation=spec))
