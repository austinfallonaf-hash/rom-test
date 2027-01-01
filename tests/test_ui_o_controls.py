import unittest
from tools.build_patch import validate_text


class UIEffectControlTests(unittest.TestCase):
    def test_nonprinting_control_keeps_full_width_line_available(self):
        validate_text({'source': r'\L\O333\C004そうごうりょく\C000が あがった！',
                       'translation': r'\L\O333\C004Overall power\C000\Nincreased!',
                       'max_cells': 16, 'max_lines': 2})
        validate_text({'source': r'\L\O331abc\L\O026\C004def\C000',
                       'translation': r'\L\O331Ghost defeated!\L\O026Got 10 \C004Medals\C000!'})
        validate_text({'source': r'\O026text',
                       'translation': r'\O0261234567890123456'})
        with self.assertRaises(ValueError):
            validate_text({'source': r'\O026text',
                           'translation': r'\O02612345678901234567'})

    def test_rejects_changed_argument_count_and_page_color_position(self):
        source = r'\L\O333\C004power\C000'
        for target in [r'\L\O332\C004power\C000',
                       r'\L\C004power\C000',
                       r'\L\O333\O333\C004power\C000',
                       r'\O333\L\C004power\C000',
                       r'\L\C004\O333power\C000']:
            with self.subTest(target=target), self.assertRaises(ValueError):
                validate_text({'source': source, 'translation': target})

    def test_rejects_injected_malformed_and_other_unknown_controls(self):
        with self.assertRaises(ValueError):
            validate_text({'source': 'text', 'translation': r'\O333text'})
        for control in [r'\O33', r'\O33X', r'\O-33', r'\Q333']:
            with self.subTest(control=control), self.assertRaises(ValueError):
                validate_text({'source': control, 'translation': control})
