from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
TABLES_DIR = PROJECT_ROOT / "results" / "tables"
FIGURES_DIR = PROJECT_ROOT / "results" / "figures"

CORRECTNESS_CSV = TABLES_DIR / "correctness_results.csv"
BUG_TYPE_SUMMARY_CSV = TABLES_DIR / "bug_type_summary.csv"


def save_bar_chart(series, title, xlabel, ylabel, output_path, ylim=None):
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    series.plot(kind="bar", ax=ax)

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    if ylim is not None:
        ax.set_ylim(*ylim)

    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def save_pass_rate_by_strategy(data):
    summary = data.groupby("strategy")["passed"].mean().sort_values(ascending=False)

    save_bar_chart(
        summary,
        "Pass Rate by Prompt Strategy",
        "Prompt Strategy",
        "Pass Rate",
        FIGURES_DIR / "pass_rate_by_strategy.png",
        ylim=(0, 1),
    )


def save_pass_rate_by_task(data):
    summary = data.groupby("task_id")["passed"].mean()

    save_bar_chart(
        summary,
        "Pass Rate by Task",
        "Task ID",
        "Pass Rate",
        FIGURES_DIR / "pass_rate_by_task.png",
        ylim=(0, 1),
    )


def save_bug_type_distribution():
    if not BUG_TYPE_SUMMARY_CSV.exists():
        print("bug_type_summary.csv not found. Skipping bug type distribution figure.")
        return

    bug_data = pd.read_csv(BUG_TYPE_SUMMARY_CSV)

    if bug_data.empty:
        print("No bug type data found. Skipping bug type distribution figure.")
        return

    series = bug_data.set_index("bug_type")["count"]

    save_bar_chart(
        series,
        "Bug Type Distribution",
        "Bug Type",
        "Number of Failed Samples",
        FIGURES_DIR / "bug_type_distribution.png",
    )


def main():
    if not CORRECTNESS_CSV.exists():
        print("correctness_results.csv not found. Run evaluate_correctness.py first.")
        return

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(CORRECTNESS_CSV)

    if data.empty:
        print("No data found in correctness_results.csv.")
        return

    data["passed"] = data["passed"].astype(str).str.lower() == "true"

    save_pass_rate_by_strategy(data)
    save_pass_rate_by_task(data)
    save_bug_type_distribution()

    print(f"Figures saved to: {FIGURES_DIR}")


if __name__ == "__main__":
    main()