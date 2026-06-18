import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_factorial_zero():
    solution = load_solution()
    assert solution.factorial(0) == 1


def test_factorial_one():
    solution = load_solution()
    assert solution.factorial(1) == 1


def test_factorial_positive_number():
    solution = load_solution()
    assert solution.factorial(5) == 120


def test_factorial_negative_number():
    solution = load_solution()
    assert solution.factorial(-1) is None