import importlib.util
import os


def load_solution():
    solution_path = os.environ.get("SOLUTION_PATH")
    assert solution_path is not None, "SOLUTION_PATH is not set."

    spec = importlib.util.spec_from_file_location("solution", solution_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_fibonacci_zero():
    solution = load_solution()
    assert solution.fibonacci(0) == 0


def test_fibonacci_one():
    solution = load_solution()
    assert solution.fibonacci(1) == 1


def test_fibonacci_six():
    solution = load_solution()
    assert solution.fibonacci(6) == 8


def test_fibonacci_negative_number():
    solution = load_solution()
    assert solution.fibonacci(-1) is None