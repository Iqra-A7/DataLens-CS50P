
import pytest

from project import (
    clean_data,
    count_missing_values,
    find_duplicate_rows,
    numeric_summary,
)

def test_count_missing_values():
    rows = [
        {"name": "Ava", "score": "10"},
        {"name": "", "score": "8"},
        {"name": "Noah", "score": " "},
    ]

    assert count_missing_values(rows) == {"name": 1, "score": 1}

def test_find_duplicate_rows():
    rows = [
        {"name": "Ava", "score": "10"},
        {"name": "Noah", "score": "8"},
        {"name": "Ava", "score": "10"},
    ]

    assert find_duplicate_rows(rows) == [
        {"name": "Ava", "score": "10"}
    ]

def test_numeric_summary():
    rows = [
        {"score": "2"},
        {"score": "4"},
        {"score": "6"},
    ]

    result = numeric_summary(rows, "score")

    assert result["count"] == 3
    assert result["mean"] == 4
    assert result["median"] == 4
    assert result["min"] == 2
    assert result["max"] == 6

def test_clean_data():
    rows = [
        {"name": "Ava", "score": "88"},
        {"name": "", "score": "76"},
        {"name": "Ava", "score": "88"},
        {"name": "Noah", "score": "91"},
    ]

    assert clean_data(rows) == [
        {"name": "Ava", "score": "88"},
        {"name": "Noah", "score": "91"},
    ]

def test_clean_data_empty():
    assert clean_data([]) == []


def test_count_missing_values_empty():
    assert count_missing_values([]) == {}


def test_find_duplicate_rows_no_duplicates():
    rows = [
        {"name": "Ava", "score": "88"},
        {"name": "Noah", "score": "76"},
    ]

    assert find_duplicate_rows(rows) == []


def test_numeric_summary_no_numbers():
    rows = [
        {"score": ""},
        {"score": "abc"},
    ]

    assert numeric_summary(rows, "score") is None
