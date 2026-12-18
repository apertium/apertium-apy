from unittest import TestCase

from apertium_apy.utils import to_alpha2_code, to_alpha3_code


class TestLanguageCodes(TestCase):
    def test_azerbaijani_alpha2_to_alpha3(self):
        self.assertEqual(to_alpha3_code('az'), 'aze')

    def test_azerbaijani_alpha2_to_alpha3_with_variant(self):
        self.assertEqual(to_alpha3_code('az_Latn'), 'aze_Latn')

    def test_azerbaijani_alpha3_to_alpha2(self):
        self.assertEqual(to_alpha2_code('aze'), 'az')
