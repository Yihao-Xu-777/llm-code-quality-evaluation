import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_find_max_positive_numbers():
    solution = load_solution()
    assert solution.find_max([1, 3, 2]) == 3


def test_find_max_negative_numbers():
    solution = load_solution()
    assert solution.find_max([-5, -2, -10]) == -2


def test_find_max_single_item():
    solution = load_solution()
    assert solution.find_max([7]) == 7


def test_find_max_empty_list():
    solution = load_solution()
    assert solution.find_max([]) is None