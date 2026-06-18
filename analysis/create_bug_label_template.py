from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_CSV = PROJECT_ROOT / "results" / "tables" / "correctness_results.csv"
BUG_LABELS_CSV = PROJECT_ROOT / "results" / "tables" / "bug_labels.csv"


def main():
    if not RESULTS_CSV.exists():
        print("correctness_results.csv not found. Run evaluate_correctness.py first.")
        return

    data = pd.read_csv(RESULTS_CSV)
    data["passed"] = data["passed"].astype(str).str.lower() == "true"

    failed = data[data["passed"] == False].copy()

    if failed.empty:
        print("No failed samples found.")
        return

    failed["bug_type"] = ""
    failed["explanation"] = ""

    output_columns = [
        "model",
        "strategy",
        "task_id",
        "solution_file",
        "bug_type",
        "explanation",
    ]

    BUG_LABELS_CSV.parent.mkdir(parents=True, exist_ok=True)
    failed[output_columns].to_csv(BUG_LABELS_CSV, index=False)

    print(f"Bug label template saved to: {BUG_LABELS_CSV}")


if __name__ == "__main__":
    main()