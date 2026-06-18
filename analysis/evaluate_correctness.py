import csv
import os
import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
GENERATED_CODE_ROOT = PROJECT_ROOT / "generated_code"
TESTS_ROOT = PROJECT_ROOT / "tests"
RESULTS_PATH = PROJECT_ROOT / "results" / "tables" / "correctness_results.csv"


def get_task_id(solution_file):
    return solution_file.stem


def get_test_file(task_id):
    return TESTS_ROOT / f"test_{task_id}.py"


def evaluate_solution(model, strategy, solution_file):
    task_id = get_task_id(solution_file)
    test_file = get_test_file(task_id)

    if not test_file.exists():
        return {
            "model": model,
            "strategy": strategy,
            "task_id": task_id,
            "solution_file": str(solution_file.relative_to(PROJECT_ROOT)),
            "test_file": str(test_file.relative_to(PROJECT_ROOT)),
            "passed": False,
            "return_code": -1,
            "notes": "Test file not found",
        }

    env = os.environ.copy()
    env["SOLUTION_PATH"] = str(solution_file)

    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(test_file), "-q"],
        cwd=PROJECT_ROOT,
        env=env,
        capture_output=True,
        text=True,
    )

    passed = result.returncode == 0

    return {
        "model": model,
        "strategy": strategy,
        "task_id": task_id,
        "solution_file": str(solution_file.relative_to(PROJECT_ROOT)),
        "test_file": str(test_file.relative_to(PROJECT_ROOT)),
        "passed": passed,
        "return_code": result.returncode,
        "notes": result.stdout.strip().replace("\n", " | "),
    }


def collect_solutions():
    solutions = []

    for model_dir in GENERATED_CODE_ROOT.iterdir():
        if not model_dir.is_dir():
            continue

        model = model_dir.name

        for strategy_dir in model_dir.iterdir():
            if not strategy_dir.is_dir():
                continue

            strategy = strategy_dir.name

            for solution_file in sorted(strategy_dir.glob("task_*.py")):
                solutions.append((model, strategy, solution_file))

    return solutions


def write_results(rows):
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "model",
        "strategy",
        "task_id",
        "solution_file",
        "test_file",
        "passed",
        "return_code",
        "notes",
    ]

    with open(RESULTS_PATH, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    solutions = collect_solutions()

    if not solutions:
        print("No generated solutions found.")
        return

    rows = []

    for model, strategy, solution_file in solutions:
        print(f"Evaluating {model} / {strategy} / {solution_file.name}")
        row = evaluate_solution(model, strategy, solution_file)
        rows.append(row)

    write_results(rows)

    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    main()