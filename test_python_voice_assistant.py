import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import python_voice_assistant as m
class T(unittest.TestCase):
    def test_remember(self):
        self.assertEqual(m.route("remember buy milk")["slot"], "buy milk")
    def test_time(self):
        self.assertEqual(m.route("what time is it")["intent"], "time")
    def test_unknown(self):
        self.assertEqual(m.route("play a song")["intent"], "unknown")
