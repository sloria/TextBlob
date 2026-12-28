import pytest

from textblob._text import RE_ENTITY2, Entities, find_tags, find_tokens


@pytest.mark.parametrize("tld", ["com", "org", "net", "edu", "de", "uk"])
def test_www_entity_matches_supported_domains(tld):
    assert RE_ENTITY2.match(f"www.example.{tld}")
    assert RE_ENTITY2.match(f"www.docs.example.{tld}")


@pytest.mark.parametrize("tld", ["c", "o", "u", "|", "io", "xyz", "company"])
def test_www_entity_rejects_invalid_or_unlisted_endings(tld):
    assert RE_ENTITY2.match(f"www.example.{tld}") is None


def test_www_entity_tagging():
    sentences = find_tokens("www.example.com www.example.c WWW.EXAMPLE.ORG.")
    assert sentences == ["www.example.com www.example.c WWW.EXAMPLE.ORG ."]
    tagged = find_tags(sentences[0].split(), entities=Entities())
    assert tagged[:3] == [
        ["www.example.com", "NNP"],
        ["www.example.c", "NN"],
        ["WWW.EXAMPLE.ORG", "NNP"],
    ]
