
from string_utils import StringUtils


string_utils = StringUtils()


# --- Позитивные тесты ---
def test_capitalize_normal():
    assert string_utils.capitalize("hello world") == "Hello world"


def test_trim_spaces_at_start():
    assert string_utils.trim("   skypro") == "skypro"


def test_contains_true():
    assert string_utils.contains("SkyPro", "S") is True


# --- Негативные тесты и тесты на граничные случаи ---
def test_trim_no_spaces():
    assert string_utils.trim("skypro") == "skypro"


def test_contains_false():
    assert string_utils.contains("SkyPro", "U") is False


# ---Тесты на дефекты ---
def test_trim_multiple_spaces():
    assert string_utils.trim("    skypro") == "skypro"


def test_delete_symbol_multiple_occurrences():
    assert string_utils.delete_symbol("banana", "a") == "bnn"


def test_delete_symbol_substring():
    assert string_utils.delete_symbol("SkyPro", "Pro") == "Sky"


def test_contains_empty_symbol():
    assert string_utils.contains("abc", "") is True
