from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESULTS_CSV = PROJECT_ROOT / "results" / "tables" / "correctness_results.csv"
FIGURES_DIR = PROJECT_ROOT / "results" / "figures"


def save_pass_rate_by_strategy(data):
    summary = data.groupby("strategy")["passed"].mean().sort_values(ascending=False)

    fig, ax = plt.subplots(figsize=(8, 5))
    summary.plot(kind="bar", ax=ax)

    ax.set_title("Pass Rate by Prompt Strategy")
    ax.set_xlabel("Prompt Strategy")
    ax.set_ylabel("Pass Rate")
    ax.set_ylim(0, 1)

    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    output_path = FIGURES_DIR / "pass_rate_by_strategy.png"
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def save_pass_rate_by_task(data):
    summary = data.groupby("task_id")["passed"].mean()

    fig, ax = plt.subplots(figsize=(8, 5))
    summary.plot(kind="bar", ax=ax)

    ax.set_title("Pass Rate by Task")
    ax.set_xlabel("Task ID")
    ax.set_ylabel("Pass Rate")
    ax.set_ylim(0, 1)

    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()

    output_path = FIGURES_DIR / "pass_rate_by_task.png"
    fig.savefig(output_path, dpi=200)
    plt.close(fig)


def main():
    if not RESULTS_CSV.exists():
        print("correctness_results.csv not found. Run evaluate_correctness.py first.")
        return

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    data = pd.read_csv(RESULTS_CSV)

    if data.empty:
        print("No data found in correctness_results.csv.")
        return

    data["passed"] = data["passed"].astype(str).str.lower() == "true"

    save_pass_rate_by_strategy(data)
    save_pass_rate_by_task(data)

    print(f"Figures saved to: {FIGURES_DIR}")


if __name__ == "__main__":
    main()