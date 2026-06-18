import os
import tempfile

import pandas as pd
import pytest

from utils import (
    detect_delimiter,
    extract_kbli_5_digit,
    hash_value_sha256,
    part_number,
)


class TestDetectDelimiter:
    def test_semicolon(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False
        ) as f:
            f.write("a;b;c\n1;2;3\n")
            fpath = f.name
        try:
            assert detect_delimiter(fpath) == ";"
        finally:
            os.unlink(fpath)

    def test_comma(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False
        ) as f:
            f.write("a,b,c\n1,2,3\n")
            fpath = f.name
        try:
            assert detect_delimiter(fpath) == ","
        finally:
            os.unlink(fpath)

    def test_tab(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".tsv", delete=False
        ) as f:
            f.write("a\tb\tc\n1\t2\t3\n")
            fpath = f.name
        try:
            assert detect_delimiter(fpath) == "\t"
        finally:
            os.unlink(fpath)

    def test_pipe(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False
        ) as f:
            f.write("a|b|c\n1|2|3\n")
            fpath = f.name
        try:
            assert detect_delimiter(fpath) == "|"
        finally:
            os.unlink(fpath)

    def test_empty_file_returns_comma(self):
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".csv", delete=False
        ) as f:
            fpath = f.name
        try:
            assert detect_delimiter(fpath) == ","
        finally:
            os.unlink(fpath)


class TestHashValue:
    def test_sha256_returns_16_chars(self):
        result = hash_value_sha256("test_value")
        assert isinstance(result, str)
        assert len(result) == 16

    def test_same_input_same_hash(self):
        assert hash_value_sha256("rahasia") == hash_value_sha256("rahasia")

    def test_different_input_different_hash(self):
        assert hash_value_sha256("rahasia1") != hash_value_sha256("rahasia2")

    def test_na_returns_empty(self):
        assert hash_value_sha256(pd.NA) == ""

    def test_none_returns_empty(self):
        assert hash_value_sha256(None) == ""

    def test_custom_length(self):
        result = hash_value_sha256("test", length=8)
        assert len(result) == 8

    def test_numeric_input(self):
        result = hash_value_sha256(12345)
        assert len(result) == 16


class TestExtractKbli:
    def test_standard_format(self):
        text = "KBLI: 56102 - Rumah Makan"
        assert extract_kbli_5_digit(text) == "56102"

    def test_lowercase(self):
        text = "kbli: 47112"
        assert extract_kbli_5_digit(text) == "47112"

    def test_with_brackets(self):
        text = "[KBLI: 56103] Warung Makan"
        assert extract_kbli_5_digit(text) == "56103"

    def test_no_kbli(self):
        text = "Toko sembako tanpa kode"
        assert extract_kbli_5_digit(text) == ""

    def test_nan_input(self):
        assert extract_kbli_5_digit(None) == ""
        assert extract_kbli_5_digit(pd.NA) == ""

    def test_multiple_kbli_takes_first(self):
        text = "KBLI: 56102 dan KBLI: 47112"
        assert extract_kbli_5_digit(text) == "56102"


class TestPartNumber:
    def test_normal_part(self):
        assert part_number("maestro_data_part_3.csv") == 3

    def test_part_with_path(self):
        assert part_number(r"folder/sub/maestro_data_part_12.csv") == 12

    def test_no_part_returns_large(self):
        assert part_number("maestro_data.csv") == 10**9

    def test_zero_padded(self):
        assert part_number("data_part_001.csv") == 1
