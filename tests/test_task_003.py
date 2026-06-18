import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_is_palindrome_simple_true():
    solution = load_solution()
    assert solution.is_palindrome("level") is True


def test_is_palindrome_simple_false():
    solution = load_solution()
    assert solution.is_palindrome("python") is False


def test_is_palindrome_ignore_case():
    solution = load_solution()
    assert solution.is_palindrome("Racecar") is True


def test_is_palindrome_ignore_spaces():
    solution = load_solution()
    assert solution.is_palindrome("nurses run") is True