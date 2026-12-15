import unittest
from shifts import compare, phrases, summarize


class Trends(unittest.TestCase):
    def test_once(self):
        self.assertEqual(summarize(["a b. A B", " ", "single"])[1]["a b"], 1)

    def test_unicode(self):
        self.assertEqual(phrases("ＦＯＯ Straße! end"), {"foo strasse"})

    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize(["  "])

    def test_unequal(self):
        a = summarize(["a b", "x"])
        b = summarize(["a b"] * 3)
        self.assertEqual(compare(a, b)[0]["change_pp"], 50)

    def test_stable(self):
        self.assertEqual(compare(summarize(["a b"]), summarize(["a b"] * 2)), [])

    def test_support(self):
        self.assertEqual(compare(summarize(["a b"]), summarize(["x"])), [])

    def test_tie(self):
        rows = compare(summarize(["a b"]), summarize(["c d"]), 1, 1)
        self.assertEqual(rows, [dict(phrase="a b", before=1, after=0, change_pp=-100)])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            compare(None, None, limit=0)
