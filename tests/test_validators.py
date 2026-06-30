"""Comprehensive tests for validators module."""

import pytest

from src.validators import (
    is_strong_password,
    is_valid_date,
    is_valid_email,
    is_valid_hex_color,
    is_valid_ipv4,
    is_valid_phone,
    is_valid_url,
    sanitize_string,
)


class TestIsValidEmail:
    def test_valid_emails(self):
        assert is_valid_email("user@example.com")
        assert is_valid_email("first.last@domain.org")
        assert is_valid_email("user+tag@sub.domain.co")
        assert is_valid_email("a@b.co")

    def test_invalid_emails(self):
        assert not is_valid_email("")
        assert not is_valid_email("noat.com")
        assert not is_valid_email("@domain.com")
        assert not is_valid_email("user@")
        assert not is_valid_email("user@.com")
        assert not is_valid_email("user@domain")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_email(123)


class TestIsValidUrl:
    def test_valid_urls(self):
        assert is_valid_url("http://example.com")
        assert is_valid_url("https://example.com")
        assert is_valid_url("https://sub.domain.org/path")
        assert is_valid_url("https://example.com/path/to/page")

    def test_invalid_urls(self):
        assert not is_valid_url("")
        assert not is_valid_url("ftp://example.com")
        assert not is_valid_url("example.com")
        assert not is_valid_url("http://")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_url(None)


class TestIsValidIpv4:
    def test_valid_ips(self):
        assert is_valid_ipv4("192.168.1.1")
        assert is_valid_ipv4("0.0.0.0")
        assert is_valid_ipv4("255.255.255.255")
        assert is_valid_ipv4("10.0.0.1")

    def test_invalid_ips(self):
        assert not is_valid_ipv4("")
        assert not is_valid_ipv4("256.1.1.1")
        assert not is_valid_ipv4("1.2.3")
        assert not is_valid_ipv4("1.2.3.4.5")
        assert not is_valid_ipv4("01.02.03.04")
        assert not is_valid_ipv4("abc.def.ghi.jkl")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_ipv4(12345)


class TestIsValidPhone:
    def test_valid_phones(self):
        assert is_valid_phone("1234567890")
        assert is_valid_phone("(123) 456-7890")
        assert is_valid_phone("+11234567890")
        assert is_valid_phone("123-456-7890")

    def test_invalid_phones(self):
        assert not is_valid_phone("")
        assert not is_valid_phone("123")
        assert not is_valid_phone("abcdefghij")
        assert not is_valid_phone("12345")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_phone(1234567890)


class TestIsStrongPassword:
    def test_strong_passwords(self):
        assert is_strong_password("Str0ng!Pass")
        assert is_strong_password("MyP@ss1234")
        assert is_strong_password("Ab1!xxxx")

    def test_weak_passwords(self):
        assert not is_strong_password("short1!")
        assert not is_strong_password("alllowercase1!")
        assert not is_strong_password("ALLUPPERCASE1!")
        assert not is_strong_password("NoDigits!!")
        assert not is_strong_password("NoSpecial1a")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_strong_password(12345678)


class TestIsValidDate:
    def test_valid_dates(self):
        assert is_valid_date("2023-01-15")
        assert is_valid_date("2000-12-31")
        assert is_valid_date("1999-06-01")

    def test_invalid_dates(self):
        assert not is_valid_date("2023-13-01")
        assert not is_valid_date("2023-00-01")
        assert not is_valid_date("not-a-date")
        assert not is_valid_date("")

    def test_custom_format(self):
        assert is_valid_date("01/15/2023", "%m/%d/%Y")
        assert not is_valid_date("2023-01-15", "%m/%d/%Y")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_date(20230115)


class TestIsValidHexColor:
    def test_valid_colors(self):
        assert is_valid_hex_color("#fff")
        assert is_valid_hex_color("#FFF")
        assert is_valid_hex_color("#000000")
        assert is_valid_hex_color("#abcdef")
        assert is_valid_hex_color("#ABC123")

    def test_invalid_colors(self):
        assert not is_valid_hex_color("")
        assert not is_valid_hex_color("fff")
        assert not is_valid_hex_color("#ff")
        assert not is_valid_hex_color("#ffff")
        assert not is_valid_hex_color("#gggggg")

    def test_type_error(self):
        with pytest.raises(TypeError):
            is_valid_hex_color(123)


class TestSanitizeString:
    def test_removes_dangerous_chars(self):
        assert sanitize_string("<script>alert('xss')</script>") == "scriptalert(xss)script"

    def test_no_dangerous_chars(self):
        assert sanitize_string("hello world") == "hello world"

    def test_empty_string(self):
        assert sanitize_string("") == ""

    def test_all_dangerous(self):
        assert sanitize_string("<>&\"'/") == ""

    def test_type_error(self):
        with pytest.raises(TypeError):
            sanitize_string(None)
