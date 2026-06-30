"""Comprehensive tests for string_utils module."""

import pytest

from src.string_utils import (
    camel_to_snake,
    capitalize_words,
    count_vowels,
    is_palindrome,
    remove_duplicates,
    reverse,
    snake_to_camel,
    truncate,
)


class TestReverse:
    def test_simple(self):
        assert reverse("hello") == "olleh"

    def test_empty(self):
        assert reverse("") == ""

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_type_error(self):
        with pytest.raises(TypeError):
            reverse(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar")

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar")

    def test_with_spaces(self):
        assert is_palindrome("A man a plan a canal Panama")

    def test_not_palindrome(self):
        assert not is_palindrome("hello")

    def test_empty(self):
        assert is_palindrome("")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_palindrome(12321)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty(self):
        assert capitalize_words("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            capitalize_words(123)


class TestCountVowels:
    def test_lowercase(self):
        assert count_vowels("hello") == 2

    def test_uppercase(self):
        assert count_vowels("AEIOU") == 5

    def test_no_vowels(self):
        assert count_vowels("bcdfg") == 0

    def test_empty(self):
        assert count_vowels("") == 0

    def test_type_error(self):
        with pytest.raises(TypeError):
            count_vowels(123)


class TestTruncate:
    def test_no_truncation_needed(self):
        assert truncate("hi", 10) == "hi"

    def test_truncation(self):
        assert truncate("hello world", 8) == "hello..."

    def test_max_length_equals_suffix(self):
        assert truncate("hello", 3) == "hel"

    def test_max_length_less_than_suffix(self):
        assert truncate("hello", 2) == "he"

    def test_type_error_string(self):
        with pytest.raises(TypeError):
            truncate(123, 5)

    def test_invalid_max_length(self):
        with pytest.raises(ValueError):
            truncate("hello", -1)

    def test_custom_suffix(self):
        assert truncate("hello world", 8, "~") == "hello w~"


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("hello_world") == "helloWorld"

    def test_single_word(self):
        assert snake_to_camel("hello") == "hello"

    def test_multiple_underscores(self):
        assert snake_to_camel("one_two_three") == "oneTwoThree"

    def test_empty(self):
        assert snake_to_camel("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("helloWorld") == "hello_world"

    def test_single_word(self):
        assert camel_to_snake("hello") == "hello"

    def test_multiple_words(self):
        assert camel_to_snake("oneTwoThree") == "one_two_three"

    def test_empty(self):
        assert camel_to_snake("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            camel_to_snake(123)


class TestRemoveDuplicates:
    def test_with_duplicates(self):
        assert remove_duplicates("aabbcc") == "abc"

    def test_no_duplicates(self):
        assert remove_duplicates("abc") == "abc"

    def test_preserves_order(self):
        assert remove_duplicates("banana") == "ban"

    def test_empty(self):
        assert remove_duplicates("") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            remove_duplicates(123)
