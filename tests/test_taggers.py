import os
import unittest

import pytest

import textblob.taggers
from textblob._text import Entities, find_tags
from textblob.base import BaseTagger

HERE = os.path.abspath(os.path.dirname(__file__))
AP_MODEL_LOC = os.path.join(HERE, "trontagger.pickle")


class TestPatternTagger(unittest.TestCase):
    def setUp(self):
        self.text = "Simple is better than complex. Complex is better than complicated."
        self.tagger = textblob.taggers.PatternTagger()

    def test_init(self):
        tagger = textblob.taggers.PatternTagger()
        assert isinstance(tagger, textblob.taggers.BaseTagger)

    def test_tag(self):
        tags = self.tagger.tag(self.text)
        assert tags == [
            ("Simple", "JJ"),
            ("is", "VBZ"),
            ("better", "JJR"),
            ("than", "IN"),
            ("complex", "JJ"),
            (".", "."),
            ("Complex", "NNP"),
            ("is", "VBZ"),
            ("better", "JJR"),
            ("than", "IN"),
            ("complicated", "VBN"),
            (".", "."),
        ]


@pytest.mark.slow
@pytest.mark.numpy
class TestNLTKTagger(unittest.TestCase):
    def setUp(self):
        self.text = "Simple is better than complex. Complex is better than complicated."
        self.tagger = textblob.taggers.NLTKTagger()

    def test_tag(self):
        tags = self.tagger.tag(self.text)
        assert tags == [
            ("Simple", "NN"),
            ("is", "VBZ"),
            ("better", "JJR"),
            ("than", "IN"),
            ("complex", "JJ"),
            (".", "."),
            ("Complex", "NNP"),
            ("is", "VBZ"),
            ("better", "JJR"),
            ("than", "IN"),
            ("complicated", "VBN"),
            (".", "."),
        ]


@pytest.mark.parametrize(
    "token",
    [
        "http://example.com/path",
        "https://example.com/path",
        "https://sub.example.co.uk/a?b=c",
        "user@example.com",
        # Domain labels may be a single character long.
        "user@a.com",
        "a@b.co",
        "user@x.io",
        "user@sub.a.com",
    ],
)
def test_entities_tag_urls_and_emails(token):
    assert find_tags([token], entities=Entities()) == [[token, "NNP"]]


@pytest.mark.parametrize(
    "token",
    [
        "example",
        "httpsx://example.com",
        "user@example",
        "user@.com",
    ],
)
def test_entities_do_not_tag_non_entities(token):
    assert find_tags([token], entities=Entities())[0][1] != "NNP"


def test_cannot_instantiate_incomplete_tagger():
    class BadTagger(BaseTagger):
        """A tagger without a tag method. How useless."""

        pass

    with pytest.raises(TypeError):
        BadTagger()


if __name__ == "__main__":
    unittest.main()
