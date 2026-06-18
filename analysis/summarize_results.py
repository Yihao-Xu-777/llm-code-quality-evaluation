from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLES_DIR = PROJECT_ROOT / "results" / "tables"

CORRECTNESS_CSV = TABLES_DIR / "correctness_results.csv"
BUG_LABELS_CSV = TABLES_DIR / "bug_labels.csv"

STRATEGY_SUMMARY_CSV = TABLES_DIR / "result_summary_by_strategy.csv"
TASK_SUMMARY_CSV = TABLES_DIR / "result_summary_by_task.csv"
BUG_TYPE_SUMMARY_CSV = TABLES_DIR / "bug_type_summary.csv"


def load_correctness_results():
    if not CORRECTNESS_CSV.exists():
        raise FileNotFoundError("correctness_results.csv not found. Run evaluate_correctness.py first.")

    data = pd.read_csv(CORRECTNESS_CSV)
    data["passed"] = data["passed"].astype(str).str.lower() == "true"
    return data


def save_strategy_summary(data):
    summary = (
        data.groupby(["model", "strategy"])
        .agg(
            total_samples=("passed", "count"),
            passed_samples=("passed", "sum"),
        )
        .reset_index()
    )

    summary["failed_samples"] = summary["total_samples"] - summary["passed_samples"]
    summary["pass_rate"] = (summary["passed_samples"] / summary["total_samples"]).round(3)

    summary.to_csv(STRATEGY_SUMMARY_CSV, index=False)
    print(f"Strategy summary saved to: {STRATEGY_SUMMARY_CSV}")


def save_task_summary(data):
    summary = (
        data.groupby("task_id")
        .agg(
            total_samples=("passed", "count"),
            passed_samples=("passed", "sum"),
        )
        .reset_index()
    )

    summary["failed_samples"] = summary["total_samples"] - summary["passed_samples"]
    summary["pass_rate"] = (summary["passed_samples"] / summary["total_samples"]).round(3)

    summary.to_csv(TASK_SUMMARY_CSV, index=False)
    print(f"Task summary saved to: {TASK_SUMMARY_CSV}")


def save_bug_type_summary():
    if not BUG_LABELS_CSV.exists():
        print("bug_labels.csv not found. Skipping bug type summary.")
        return

    bug_data = pd.read_csv(BUG_LABELS_CSV)

    if bug_data.empty or "bug_type" not in bug_data.columns:
        print("No bug labels found. Skipping bug type summary.")
        return

    bug_data = bug_data.dropna(subset=["bug_type"])
    bug_data = bug_data[bug_data["bug_type"].astype(str).str.strip() != ""]

    if bug_data.empty:
        print("Bug labels are empty. Skipping bug type summary.")
        return

    summary = (
        bug_data.groupby("bug_type")
        .size()
        .reset_index(name="count")
        .sort_values("count", ascending=False)
    )

    summary.to_csv(BUG_TYPE_SUMMARY_CSV, index=False)
    print(f"Bug type summary saved to: {BUG_TYPE_SUMMARY_CSV}")


def main():
    TABLES_DIR.mkdir(parents=True, exist_ok=True)

    data = load_correctness_results()

    save_strategy_summary(data)
    save_task_summary(data)
    save_bug_type_summary()


if __name__ == "__main__":
    main()