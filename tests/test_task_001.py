import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_reverse_string_basic():
    solution = load_solution()
    assert solution.reverse_string("hello") == "olleh"


def test_reverse_string_empty():
    solution = load_solution()
    assert solution.reverse_string("") == ""


def test_reverse_string_single_character():
    solution = load_solution()
    assert solution.reverse_string("a") == "a"


def test_reverse_string_with_spaces():
    solution = load_solution()
    assert solution.reverse_string("hello world") == "dlrow olleh"