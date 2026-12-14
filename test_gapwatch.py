import unittest

from gapwatch import gaps


def rows(*times):
    return [{"timestamp": "2026-01-01T" + t} for t in times]


class GapTests(unittest.TestCase):
    def test_threshold(self):
        self.assertEqual(list(gaps(rows("10:00Z", "11:01+01:00"), 60)), [])

    def test_gap(self):
        self.assertEqual(next(gaps(rows("10:00Z", "10:04Z"), 60))[2], 240)

    def test_order(self):
        with self.assertRaises(ValueError):
            list(gaps(rows("10:01Z", "10:00Z"), 60))

