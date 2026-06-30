"""String utility functions."""


def reverse(s):
    """Reverse a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return s[::-1]


def is_palindrome(s):
    """Check if a string is a palindrome (case-insensitive, ignoring spaces)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = "".join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]


def capitalize_words(s):
    """Capitalize the first letter of each word."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return " ".join(word.capitalize() for word in s.split(" "))


def count_vowels(s):
    """Count the number of vowels in a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return sum(1 for c in s.lower() if c in "aeiou")


def truncate(s, max_length, suffix="..."):
    """Truncate a string to max_length, adding suffix if truncated."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    if not isinstance(max_length, int) or max_length < 0:
        raise ValueError("max_length must be a non-negative integer")
    if len(s) <= max_length:
        return s
    if max_length <= len(suffix):
        return s[:max_length]
    return s[: max_length - len(suffix)] + suffix


def snake_to_camel(s):
    """Convert snake_case string to camelCase."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    parts = s.split("_")
    if not parts:
        return s
    return parts[0] + "".join(word.capitalize() for word in parts[1:])


def camel_to_snake(s):
    """Convert camelCase string to snake_case."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    result = []
    for i, c in enumerate(s):
        if c.isupper() and i > 0:
            result.append("_")
        result.append(c.lower())
    return "".join(result)


def remove_duplicates(s):
    """Remove duplicate characters from a string, preserving order."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    seen = set()
    result = []
    for c in s:
        if c not in seen:
            seen.add(c)
            result.append(c)
    return "".join(result)
