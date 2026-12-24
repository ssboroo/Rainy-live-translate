import unittest
from talivesub.translator import system_prompt
from talivesub.models import APP_NAME, LANGUAGES

class MongolianPromptTests(unittest.TestCase):
    def test_target(self):
        for source in LANGUAGES:
            self.assertIn('Mongolian Cyrillic', system_prompt(source))
    def test_brand(self):
        self.assertEqual(APP_NAME, 'RAINY LIVE TRANSLATE')

if __name__ == '__main__':
    unittest.main()
