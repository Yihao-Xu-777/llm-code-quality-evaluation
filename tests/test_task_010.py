import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_word_frequency_basic():
    solution = load_solution()
    assert solution.word_frequency("hello hello world") == {"hello": 2, "world": 1}


def test_word_frequency_ignore_case():
    solution = load_solution()
    assert solution.word_frequency("Python python PYTHON") == {"python": 3}


def test_word_frequency_ignore_punctuation():
    solution = load_solution()
    assert solution.word_frequency("Hello, world! Hello.") == {"hello": 2, "world": 1}


def test_word_frequency_empty_string():
    solution = load_solution()
    assert solution.word_frequency("") == {}