# LLM Code Quality Evaluation

An empirical study evaluating the correctness of LLM-generated Python code for introductory programming tasks.

## Background

Large language models can generate code for programming tasks, but generated code may still contain logic errors, edge case failures, or requirement misunderstandings.

This project evaluates LLM-generated Python code using unit tests, prompt comparison, CSV result generation, and visualization.

## Research Questions

- RQ1: How often does LLM-generated code pass unit tests for beginner-level Python tasks?
- RQ2: Does an improved prompt lead to higher correctness than a zero-shot prompt?
- RQ3: Which tasks are more likely to fail?

## Project Structure

```text
llm-code-quality-evaluation/
├── prompts/
│   ├── zero_shot_prompts.md
│   └── improved_prompts.md
├── tasks/
│   ├── task_list.csv
│   └── reference_solutions/
├── generated_code/
│   └── gpt/
│       ├── zero_shot/
│       └── improved_prompt/
├── tests/
│   ├── test_task_001.py
│   ├── test_task_002.py
│   ├── test_task_003.py
│   ├── test_task_004.py
│   └── test_task_005.py
├── analysis/
│   ├── evaluate_correctness.py
│   └── generate_figures.py
├── results/
│   ├── tables/
│   │   └── correctness_results.csv
│   └── figures/
│       ├── pass_rate_by_strategy.png
│       └── pass_rate_by_task.png
├── docs/
│   ├── bug_taxonomy.md
│   └── mini_report.md
├── README.md
└── requirements.txt
```

## Task Set

The current version includes five beginner-level Python tasks:

| Task ID | Function Name | Description |
|---|---|---|
| task_001 | reverse_string | Reverse a string |
| task_002 | count_vowels | Count vowels in a string |
| task_003 | is_palindrome | Check whether a string is a palindrome |
| task_004 | find_max | Find the maximum number in a list |
| task_005 | remove_duplicates | Remove duplicates while preserving order |

## Prompt Strategies

This project compares two prompt strategies:

| Strategy | Description |
|---|---|
| zero_shot | A simple prompt asking the LLM to write the function |
| improved_prompt | A more detailed prompt with requirements and edge cases |

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Evaluate all generated code samples:

```bash
python analysis/evaluate_correctness.py
```

Generate result figures:

```bash
python analysis/generate_figures.py
```

Run a single test manually in PowerShell:

```powershell
$env:SOLUTION_PATH="generated_code/gpt/zero_shot/task_001.py"
python -m pytest tests/test_task_001.py
```

## Results

The correctness results are saved in:

```text
results/tables/correctness_results.csv
```

The result figures are saved in:

```text
results/figures/pass_rate_by_strategy.png
results/figures/pass_rate_by_task.png
```

### Pass Rate by Prompt Strategy

![Pass Rate by Prompt Strategy](results/figures/pass_rate_by_strategy.png)

### Pass Rate by Task

![Pass Rate by Task](results/figures/pass_rate_by_task.png)

## Bug Taxonomy

The bug taxonomy is documented in:

```text
docs/bug_taxonomy.md
```

The current categories include syntax error, function name error, logic error, edge case error, type handling error, requirement misunderstanding, and no error detected.

## Mini Report

A short project report is available in:

```text
docs/mini_report.md
```

## Current Limitations

- The current version includes only five tasks.
- Only one LLM model is evaluated.
- The evaluation focuses mainly on correctness.
- Unit tests may not cover all possible cases.
- Readability and maintainability metrics are not included yet.

## Future Work

- Expand the task set to 30-50 tasks
- Evaluate multiple LLM models
- Add complexity and readability metrics
- Add manual bug categorization
- Compare more prompt strategies
- Generate a full research-style report

## License

This project is licensed under the MIT License.