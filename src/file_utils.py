"""File utility functions."""

import csv
import json
import os


def read_text(filepath):
    """Read and return the contents of a text file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text(filepath, content):
    """Write text content to a file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not isinstance(content, str):
        raise TypeError("content must be a string")
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def read_json(filepath):
    """Read and parse a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(filepath, data, indent=2):
    """Write data to a JSON file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath):
    """Read a CSV file and return a list of dictionaries."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not data:
        raise ValueError("data must not be empty")
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def get_file_size(filepath):
    """Return the size of a file in bytes."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")
    return os.path.getsize(filepath)


def list_files(directory, extension=None):
    """List files in a directory, optionally filtered by extension."""
    if not isinstance(directory, str):
        raise TypeError("directory must be a string")
    if not os.path.isdir(directory):
        raise NotADirectoryError(f"Not a directory: {directory}")
    files = []
    for f in os.listdir(directory):
        full_path = os.path.join(directory, f)
        if os.path.isfile(full_path):
            if extension is None or f.endswith(extension):
                files.append(f)
    return sorted(files)


def file_exists(filepath):
    """Check if a file exists."""
    if not isinstance(filepath, str):
        raise TypeError("filepath must be a string")
    return os.path.exists(filepath) and os.path.isfile(filepath)
