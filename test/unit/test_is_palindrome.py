import pytest

from main import is_palindrome


@pytest.mark.parametrize(
    "input_str, expected",
    [
        pytest.param("abcba", True, id="simple-palindrome"),
        pytest.param("abcde", False, id="simple-not-palindrome"),
        pytest.param("Mr owl ate my metal worm", True, id="sentence-with-spaces"),
        pytest.param("Never Odd Or Even", True, id="mixed-case-sentence"),
        pytest.param("Never Even Or Odd", False, id="sentence-not-palindrome"),
        pytest.param("", True, id="empty-string"),
        pytest.param(" ", True, id="single-space"),
        pytest.param("a", True, id="single-char"),
        pytest.param(
            "A man, a plan, a canal: Panama!", True, id="punctuation-and-spaces"
        ),
        pytest.param("race, a car!", False, id="punctuation-not-palindrome"),
        pytest.param("12321", True, id="numeric-palindrome"),
        pytest.param("12345", False, id="numeric-not-palindrome"),
        pytest.param("Aa", True, id="case-insensitive"),
        pytest.param("Ab", False, id="two-char-not-palindrome"),
        pytest.param("   ", True, id="only-spaces"),
        pytest.param("!@#@!", True, id="only-symbols-palindrome"),
        pytest.param("!@#$%", True, id="only-symbols-no-alnum"),
    ],
)
def test_is_palindrome(input_str: str, expected: bool) -> None:
    assert is_palindrome(input_str) == expected
