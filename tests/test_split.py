# -*- coding: utf-8 -*-

import unittest
from select import PIPE_BUF

from tornado.testing import AsyncTestCase, gen_test

from apertium_apy.utils.translation import FlushingPipeline, split_for_translation


class TestSplitForTranslation(unittest.TestCase):
    def test_short_text_is_not_split(self):
        self.assertEqual(split_for_translation('Hello. World.', n_users=1), ['Hello. World.'])
        self.assertEqual(split_for_translation('', n_users=1), [])

    def test_no_text_is_lost(self):
        texts = {
            'sentences': 'This is a sentence. ' * 5000,
            'no spaces': 'a' * 100001,
            'multibyte': 'Дәреслек 言語 🙂. ' * 5000,
        }
        for name, text in texts.items():
            for n_users in 1, 5:
                with self.subTest(name, n_users=n_users):
                    parts = split_for_translation(text, n_users=n_users)
                    self.assertGreater(len(parts), 10)
                    self.assertEqual(''.join(parts), text)
                    if n_users == 1:
                        self.assertLessEqual(max(len(part.encode('utf-8')) for part in parts), PIPE_BUF)


class TestFlushingPipeline(AsyncTestCase):
    @gen_test
    def test_long_text(self):
        text = 'This is a sentence. ' * 5000
        pipeline = FlushingPipeline(10, [['cat']])
        translated = yield pipeline.translate(text, deformat=False, reformat=False)
        self.assertEqual(translated, text)
