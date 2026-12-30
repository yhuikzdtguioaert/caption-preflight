import unittest
from captions import audit

class Captions(unittest.TestCase):
    def test_overlap(self):
        text = "1\n00:00:00,000 --> 00:00:02,000\nHello\n\n2\n00:00:01,900 --> 00:00:04,000\nNext"
        self.assertEqual(audit(text), [(2, 'overlap')])

    def test_bad_block(self):
        self.assertEqual(audit('1\nbroken'), [(1, 'invalid block')])

    def test_backward(self):
        self.assertEqual(audit('1\n00:00:02,000 --> 00:00:01,000\nHi'), [(1, 'invalid duration')])

    def test_empty(self):
        self.assertEqual(audit('1\n00:00:00,000 --> 00:00:02,000'), [(1, 'empty caption')])

    def test_fast(self):
        self.assertEqual(audit('1\n00:00:00,000 --> 00:00:00,100\nHello'), [(1, 'over 20 chars/sec')])

    def test_cli(self):
        import subprocess, sys, json
        result = subprocess.run([sys.executable, 'captions.py', 'example.srt'], capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)['example.srt'], [[2, 'over 20 chars/sec'], [2, 'overlap']])
