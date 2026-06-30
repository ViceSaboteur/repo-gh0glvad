"""Comprehensive tests for file_utils module."""

import json
import os
import tempfile

import pytest

from src.file_utils import (
    file_exists,
    get_file_size,
    list_files,
    read_csv,
    read_json,
    read_text,
    write_csv,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadText:
    def test_read_existing_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        with open(path, "w") as f:
            f.write("hello world")
        assert read_text(path) == "hello world"

    def test_read_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            read_text("/nonexistent/path/file.txt")

    def test_type_error(self):
        with pytest.raises(TypeError):
            read_text(123)

    def test_read_unicode(self, tmp_dir):
        path = os.path.join(tmp_dir, "unicode.txt")
        content = "Hello \u00e9\u00e8\u00ea \u00fc\u00f6\u00e4"
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        assert read_text(path) == content


class TestWriteText:
    def test_write_new_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "output.txt")
        write_text(path, "test content")
        with open(path) as f:
            assert f.read() == "test content"

    def test_write_creates_directories(self, tmp_dir):
        path = os.path.join(tmp_dir, "sub", "dir", "file.txt")
        write_text(path, "nested")
        with open(path) as f:
            assert f.read() == "nested"

    def test_write_overwrites(self, tmp_dir):
        path = os.path.join(tmp_dir, "overwrite.txt")
        write_text(path, "first")
        write_text(path, "second")
        with open(path) as f:
            assert f.read() == "second"

    def test_type_error_filepath(self):
        with pytest.raises(TypeError):
            write_text(123, "content")

    def test_type_error_content(self):
        with pytest.raises(TypeError):
            write_text("path.txt", 123)


class TestReadJson:
    def test_read_json_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"key": "value", "number": 42}
        with open(path, "w") as f:
            json.dump(data, f)
        result = read_json(path)
        assert result == data

    def test_read_nonexistent_json(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/data.json")

    def test_type_error(self):
        with pytest.raises(TypeError):
            read_json(None)


class TestWriteJson:
    def test_write_json_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "output.json")
        data = {"name": "test", "values": [1, 2, 3]}
        write_json(path, data)
        with open(path) as f:
            result = json.load(f)
        assert result == data

    def test_write_json_creates_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "nested", "output.json")
        write_json(path, {"a": 1})
        assert os.path.exists(path)

    def test_type_error(self):
        with pytest.raises(TypeError):
            write_json(123, {})


class TestReadCsv:
    def test_read_csv_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        with open(path, "w", newline="") as f:
            f.write("name,age\nAlice,30\nBob,25\n")
        result = read_csv(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[0]["age"] == "30"
        assert result[1]["name"] == "Bob"

    def test_read_nonexistent_csv(self):
        with pytest.raises(FileNotFoundError):
            read_csv("/nonexistent/data.csv")

    def test_type_error(self):
        with pytest.raises(TypeError):
            read_csv(42)


class TestWriteCsv:
    def test_write_csv_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "output.csv")
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv(path, data)
        result = read_csv(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"

    def test_write_csv_with_fieldnames(self, tmp_dir):
        path = os.path.join(tmp_dir, "output.csv")
        data = [{"name": "Alice", "age": "30"}]
        write_csv(path, data, fieldnames=["name", "age"])
        result = read_csv(path)
        assert result[0]["name"] == "Alice"

    def test_write_csv_creates_dirs(self, tmp_dir):
        path = os.path.join(tmp_dir, "nested", "output.csv")
        data = [{"col": "val"}]
        write_csv(path, data)
        assert os.path.exists(path)

    def test_write_csv_empty_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "empty.csv")
        with pytest.raises(ValueError):
            write_csv(path, [])

    def test_type_error(self):
        with pytest.raises(TypeError):
            write_csv(123, [{"a": 1}])


class TestGetFileSize:
    def test_get_size(self, tmp_dir):
        path = os.path.join(tmp_dir, "sized.txt")
        with open(path, "w") as f:
            f.write("12345")
        assert get_file_size(path) == 5

    def test_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            get_file_size("/nonexistent/file.txt")

    def test_type_error(self):
        with pytest.raises(TypeError):
            get_file_size(None)


class TestListFiles:
    def test_list_all_files(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        os.mkdir(os.path.join(tmp_dir, "subdir"))
        files = list_files(tmp_dir)
        assert files == ["a.txt", "b.py", "c.txt"]

    def test_list_with_extension_filter(self, tmp_dir):
        for name in ["a.txt", "b.py", "c.txt"]:
            with open(os.path.join(tmp_dir, name), "w") as f:
                f.write("")
        files = list_files(tmp_dir, extension=".txt")
        assert files == ["a.txt", "c.txt"]

    def test_not_a_directory(self, tmp_dir):
        path = os.path.join(tmp_dir, "file.txt")
        with open(path, "w") as f:
            f.write("")
        with pytest.raises(NotADirectoryError):
            list_files(path)

    def test_type_error(self):
        with pytest.raises(TypeError):
            list_files(123)


class TestFileExists:
    def test_existing_file(self, tmp_dir):
        path = os.path.join(tmp_dir, "exists.txt")
        with open(path, "w") as f:
            f.write("")
        assert file_exists(path)

    def test_nonexistent_file(self):
        assert not file_exists("/nonexistent/file.txt")

    def test_directory_returns_false(self, tmp_dir):
        assert not file_exists(tmp_dir)

    def test_type_error(self):
        with pytest.raises(TypeError):
            file_exists(42)
