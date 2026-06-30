"""Input validation utility functions."""

import re


def is_valid_email(email):
    """Check if a string is a valid email address."""
    if not isinstance(email, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_url(url):
    """Check if a string is a valid URL."""
    if not isinstance(url, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+(?:\.[a-zA-Z]{2,})(?:/[^\s]*)?$"
    return bool(re.match(pattern, url))


def is_valid_ipv4(ip):
    """Check if a string is a valid IPv4 address."""
    if not isinstance(ip, str):
        raise TypeError("Input must be a string")
    parts = ip.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
        if len(part) > 1 and part[0] == "0":
            return False
    return True


def is_valid_phone(phone):
    """Check if a string is a valid phone number (US format)."""
    if not isinstance(phone, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[\s\-\(\)]", "", phone)
    pattern = r"^\+?1?\d{10}$"
    return bool(re.match(pattern, cleaned))


def is_strong_password(password):
    """Check if a password meets strength requirements.

    Requirements:
    - At least 8 characters
    - At least one uppercase letter
    - At least one lowercase letter
    - At least one digit
    - At least one special character
    """
    if not isinstance(password, str):
        raise TypeError("Input must be a string")
    if len(password) < 8:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False
    return True


def is_valid_date(date_str, fmt="%Y-%m-%d"):
    """Check if a string is a valid date in the given format."""
    if not isinstance(date_str, str):
        raise TypeError("Input must be a string")
    from datetime import datetime

    try:
        datetime.strptime(date_str, fmt)
        return True
    except ValueError:
        return False


def is_valid_hex_color(color):
    """Check if a string is a valid hex color code."""
    if not isinstance(color, str):
        raise TypeError("Input must be a string")
    pattern = r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$"
    return bool(re.match(pattern, color))


def sanitize_string(s):
    """Remove potentially dangerous characters from a string."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    dangerous_chars = ["<", ">", "&", '"', "'", "/"]
    result = s
    for char in dangerous_chars:
        result = result.replace(char, "")
    return result
