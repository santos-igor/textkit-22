import unittest

from textkit.slug import slugify


class SlugTest(unittest.TestCase):
    def test_lowercases_words_and_joins_them_with_dashes(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_drops_punctuation(self):
        self.assertEqual(slugify("what's new?"), "what-s-new")


if __name__ == "__main__":
    unittest.main()
