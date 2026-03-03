def is_palindrome(s: str) -> bool:
    parsed_s = "".join((char.lower() for char in s if char.isalnum()))
    return parsed_s == parsed_s[::-1]
