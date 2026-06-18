import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_count_vowels_basic():
    solution = load_solution()
    assert solution.count_vowels("hello") == 2


def test_count_vowels_uppercase():
    solution = load_solution()
    assert solution.count_vowels("AEIOU") == 5


def test_count_vowels_no_vowels():
    solution = load_solution()
    assert solution.count_vowels("rhythm") == 0


def test_count_vowels_empty_string():
    solution = load_solution()
    assert solution.count_vowels("") == 0