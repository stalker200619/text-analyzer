import pytest
from analyzer import (
    tokenize,
    count_words,
    most_common_words,
    average_word_length,
    count_sentences,
    analyze,
)


def test_tokenize_lowercase_and_punctuation():
    assert tokenize("Hello, World!") == ["hello", "world"]


def test_count_words():
    assert count_words(tokenize("one two three")) == 3


def test_most_common_words():
    words = ["a", "b", "a", "c", "a", "b"]
    assert most_common_words(words, 2) == [("a", 3), ("b", 2)]


def test_most_common_min_length():
    words = ["a", "a", "star", "star", "star"]
    assert most_common_words(words, 1, min_length=2) == [("star", 3)]


def test_average_word_length():
    assert average_word_length(["ab", "abcd"]) == pytest.approx(3.0)


def test_average_word_length_empty():
    assert average_word_length([]) == 0.0


def test_count_sentences():
    assert count_sentences("Hi. How are you? Fine!") == 3


def test_analyze_empty_text():
    stats = analyze("")
    assert stats["words"] == 0
    assert stats["most_common"] == []