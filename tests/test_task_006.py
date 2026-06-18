import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_sum_even_numbers_basic():
    solution = load_solution()
    assert solution.sum_even_numbers([1, 2, 3, 4, 5, 6]) == 12


def test_sum_even_numbers_empty_list():
    solution = load_solution()
    assert solution.sum_even_numbers([]) == 0


def test_sum_even_numbers_no_even_numbers():
    solution = load_solution()
    assert solution.sum_even_numbers([1, 3, 5]) == 0


def test_sum_even_numbers_with_negative_numbers():
    solution = load_solution()
    assert solution.sum_even_numbers([-2, -1, 0, 3, 4]) == 2