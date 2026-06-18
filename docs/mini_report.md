# Mini Report: LLM Code Quality Evaluation

## 1. Introduction

Large language models can generate code for programming tasks, but the quality of generated code may vary depending on task type, prompt design, and edge cases. This project evaluates the correctness of LLM-generated Python code for introductory programming tasks.

## 2. Objective

The objective of this project is to conduct a small empirical study on LLM-generated code quality using unit tests and prompt comparison.

## 3. Research Questions

RQ1: How often does LLM-generated code pass unit tests for beginner-level Python tasks?

RQ2: Does an improved prompt lead to higher correctness than a zero-shot prompt?

RQ3: What types of tasks are more likely to fail?

## 4. Methodology

Five introductory Python programming tasks were selected. For each task, two prompt strategies were used:

- Zero-shot prompt
- Improved prompt with explicit requirements and edge cases

The generated code was saved without manual correction. Unit tests were then used to evaluate functional correctness. The results were stored in CSV format and visualized using matplotlib.

## 5. Dataset

The V2 dataset contains:

- 10 programming tasks
- 2 prompt strategies
- 1 LLM model
- 20 generated code samples

The tasks cover strings, lists, recursion, numerical computation, sorting, and dictionary-based text processing.

## 6. Results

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

The `zero_shot` prompt only provides a simple task description, while the `improved_prompt` includes more explicit input-output requirements and edge case instructions. Therefore, this comparison helps evaluate whether prompt detail affects the correctness of LLM-generated code.

### Pass Rate by Task

![Pass Rate by Task](results/figures/pass_rate_by_task.png)

This figure shows the pass rate for each programming task.

Tasks with lower pass rates may contain more edge cases or more detailed requirements, such as handling uppercase input, empty lists, negative numbers, punctuation, or order preservation.

### Bug Type Distribution

![Bug Type Distribution](results/figures/bug_type_distribution.png)

This figure summarizes the manually labeled bug types for failed generated code samples.

The bug type analysis helps explain why generated code fails, rather than only reporting whether it passes or fails.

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

The bug type analysis makes the project closer to a small empirical software engineering study because it does not only record pass/fail results, but also explains the common failure reasons in generated code.


## 7. Discussion

The results can be used to compare the effectiveness of different prompt strategies. The zero-shot prompt provides only a simple task description, while the improved prompt includes clearer requirements and edge case instructions.

Some zero-shot solutions fail because they do not handle edge cases such as uppercase input, empty lists, negative numbers, punctuation, or order preservation. This suggests that prompt detail can affect the correctness of generated code.

The improved prompt strategy is expected to achieve a higher pass rate because it gives the model more explicit instructions about input, output, and edge cases.

## 8. Bug Type Analysis

In V2, failed generated code samples were manually labeled using the bug taxonomy. The current bug categories include:

* Edge Case Error
* Logic Error
* Requirement Misunderstanding
* Syntax Error
* Function Name Error
* Type Handling Error

This allows the project to go beyond simple pass/fail correctness evaluation and analyze why generated code fails.

The bug type summary is stored in:

* `results/tables/bug_type_summary.csv`

The bug type distribution figure is stored in:

* `results/figures/bug_type_distribution.png`

## 9. Threats to Validity

Several threats may affect the validity of this evaluation:

* Only ten tasks are included in the V2 version.
* Only one LLM model is evaluated.
* Unit tests may not cover all possible edge cases.
* The tasks are beginner-level and may not represent complex software engineering tasks.
* Generated code was evaluated mainly by correctness.
* Bug type labels were assigned manually and may involve subjective judgment.

## 10. Future Work

Future work includes:

* Expanding the task set to 30-50 tasks
* Evaluating multiple LLM models
* Adding readability and maintainability metrics
* Comparing more prompt strategies
* Improving the bug taxonomy
* Generating a full research-style report

## 11. Conclusion

This project demonstrates a small but reproducible empirical workflow for evaluating LLM-generated code using prompts, unit tests, CSV results, bug labeling, and visualizations.


## 7. Discussion

The results can be used to compare the effectiveness of different prompt strategies. If the improved prompt achieves a higher pass rate, this suggests that explicit requirements and edge case instructions may help improve generated code correctness.

## 8. Threats to Validity

Several threats may affect the validity of this evaluation:

- Only five tasks are included in the first version.
- Only one LLM model is evaluated.
- Unit tests may not cover all possible edge cases.
- The tasks are beginner-level and may not represent complex software engineering tasks.
- Generated code was evaluated mainly by correctness, not readability or maintainability.

## 9. Future Work

Future work includes:

- Expanding the task set to 30-50 tasks
- Evaluating multiple LLM models
- Adding readability and maintainability metrics
- Categorizing failed outputs using the bug taxonomy
- Comparing different prompt strategies in more detail

## 10. Conclusion

This project demonstrates a small but reproducible empirical workflow for evaluating LLM-generated code using prompts, unit tests, CSV results, and visualizations.