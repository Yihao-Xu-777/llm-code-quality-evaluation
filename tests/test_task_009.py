import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_merge_sorted_lists_basic():
    solution = load_solution()
    assert solution.merge_sorted_lists([1, 3, 5], [2, 4, 6]) == [1, 2, 3, 4, 5, 6]


def test_merge_sorted_lists_with_empty_list():
    solution = load_solution()
    assert solution.merge_sorted_lists([], [1, 2, 3]) == [1, 2, 3]


def test_merge_sorted_lists_with_duplicates():
    solution = load_solution()
    assert solution.merge_sorted_lists([1, 2, 2], [2, 3]) == [1, 2, 2, 2, 3]


def test_merge_sorted_lists_with_negative_numbers():
    solution = load_solution()
    assert solution.merge_sorted_lists([-3, -1, 2], [-2, 0, 4]) == [-3, -2, -1, 0, 2, 4]