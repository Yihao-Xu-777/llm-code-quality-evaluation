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

The current dataset contains:

- 5 programming tasks
- 2 prompt strategies
- 1 LLM model
- 10 generated code samples

## 6. Results

The evaluation results are stored in:

- `results/tables/correctness_results.csv`

The generated figures are stored in:

- `results/figures/pass_rate_by_strategy.png`
- `results/figures/pass_rate_by_task.png`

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