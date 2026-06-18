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
│       │   ├── task_001.py
│       │   ├── task_002.py
│       │   ├── task_003.py
│       │   ├── task_004.py
│       │   ├── task_005.py
│       │   ├── task_006.py
│       │   ├── task_007.py
│       │   ├── task_008.py
│       │   ├── task_009.py
│       │   └── task_010.py
│       └── improved_prompt/
│           ├── task_001.py
│           ├── task_002.py
│           ├── task_003.py
│           ├── task_004.py
│           ├── task_005.py
│           ├── task_006.py
│           ├── task_007.py
│           ├── task_008.py
│           ├── task_009.py
│           └── task_010.py
├── tests/
│   ├── test_task_001.py
│   ├── test_task_002.py
│   ├── test_task_003.py
│   ├── test_task_004.py
│   ├── test_task_005.py
│   ├── test_task_006.py
│   ├── test_task_007.py
│   ├── test_task_008.py
│   ├── test_task_009.py
│   └── test_task_010.py
├── analysis/
│   ├── evaluate_correctness.py
│   ├── create_bug_label_template.py
│   ├── summarize_results.py
│   └── generate_figures.py
├── results/
│   ├── tables/
│   │   ├── correctness_results.csv
│   │   ├── result_summary_by_strategy.csv
│   │   ├── result_summary_by_task.csv
│   │   ├── bug_labels.csv
│   │   └── bug_type_summary.csv
│   └── figures/
│       ├── pass_rate_by_strategy.png
│       ├── pass_rate_by_task.png
│       └── bug_type_distribution.png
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

V2 also generates additional summary tables:

```text
results/tables/result_summary_by_strategy.csv
results/tables/result_summary_by_task.csv
results/tables/bug_labels.csv
results/tables/bug_type_summary.csv
```

The result figures are saved in:

```text
results/figures/pass_rate_by_strategy.png
results/figures/pass_rate_by_task.png
results/figures/bug_type_distribution.png
```

### Pass Rate by Prompt Strategy

![Pass Rate by Prompt Strategy](results/figures/pass_rate_by_strategy.png)

This figure compares the overall pass rate of the two prompt strategies: `zero_shot` and `improved_prompt`.

### Pass Rate by Task

![Pass Rate by Task](results/figures/pass_rate_by_task.png)

This figure shows the pass rate for each programming task. Tasks with lower pass rates may contain more edge cases or more detailed requirements.

### Bug Type Distribution

![Bug Type Distribution](results/figures/bug_type_distribution.png)

This figure summarizes the manually labeled bug types for failed generated code samples.

## V2 Update

In V2, the project was expanded from 5 tasks to 10 tasks and from 10 generated code samples to 20 generated code samples.

The current version includes:

* 10 beginner-level Python programming tasks
* 2 prompt strategies: `zero_shot` and `improved_prompt`
* 20 generated code samples
* unit-test-based correctness evaluation
* manual bug type labeling for failed samples
* result summary by prompt strategy
* result summary by task
* bug type distribution analysis
* visualization of correctness and bug type results

## Interpretation

The V2 results are used to compare how different prompt strategies affect the correctness of LLM-generated code.

The `zero_shot` prompt provides only a simple task description, so some generated solutions fail on edge cases or miss detailed requirements. For example, some zero-shot solutions fail to handle uppercase input, empty lists, negative numbers, punctuation, or order preservation.

The `improved_prompt` strategy provides clearer input-output requirements and edge case instructions. Therefore, it is expected to achieve a higher pass rate than the zero-shot strategy.

The bug type analysis helps explain why generated code fails, rather than only reporting whether it passes or fails. This makes the project closer to a small empirical software engineering study.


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