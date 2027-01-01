import unittest

from textblob.en import parse as pattern_parse
from textblob.en import tokenize
from textblob.parsers import PatternParser


class TestPatternParser(unittest.TestCase):
    def setUp(self):
        self.parser = PatternParser()
        self.text = "And now for something completely different."

    def test_quotes_around_contracted_negation(self):
        assert tokenize("She said 'it isn't good' and ‘it isn’t bad’.") == [
            "She said ' it is n't good ' and ‘ it is n't bad ’ ."
        ]

    def test_parse(self):
        assert self.parser.parse(self.text) == pattern_parse(self.text)


if __name__ == "__main__":
    unittest.main()
