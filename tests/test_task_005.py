import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_remove_duplicates_numbers():
    solution = load_solution()
    assert solution.remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]


def test_remove_duplicates_strings():
    solution = load_solution()
    assert solution.remove_duplicates(["a", "b", "a", "c"]) == ["a", "b", "c"]


def test_remove_duplicates_empty_list():
    solution = load_solution()
    assert solution.remove_duplicates([]) == []


def test_remove_duplicates_no_duplicates():
    solution = load_solution()
    assert solution.remove_duplicates([1, 2, 3]) == [1, 2, 3]