import pytest

from main import is_palindrome


@pytest.mark.parametrize(
    "input_str, expected",
    [
        ("abcba", True),
        # ("abcde", False),
        # ("Mr owl ate my metal worm", True),
        # ("Never Odd Or Even", True),
        # ("Never Even Or Odd", False),
    ],
)
def test_is_palindrome(input_str: str, expected: bool) -> None:
    assert is_palindrome(input_str) == expected
