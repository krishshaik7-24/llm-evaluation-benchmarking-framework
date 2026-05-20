# LLM Evaluation & Benchmarking Framework

## Project Overview

This project is an LLM Evaluation and Benchmarking Framework built to compare the performance of different Large Language Models such as GPT, Claude, and Gemini.

The framework evaluates model responses using ranking-based metrics like MRR and NDCG. It checks how well each model ranks relevant answers compared to the expected answers.

This project helps generate standardized benchmark reports so teams can compare LLM performance and choose the best model configuration for enterprise use cases.

---

## Models Compared

- GPT
- Claude
- Gemini

---

## Evaluation Metrics

## 1. MRR - Mean Reciprocal Rank

MRR measures how quickly the first relevant answer appears in the model output.

If the correct answer appears at the first position, the MRR score is high. If the correct answer appears lower in the ranking, the score becomes lower.

## 2. NDCG - Normalized Discounted Cumulative Gain

NDCG measures the overall ranking quality of model responses.

It gives higher importance to relevant answers that appear near the top of the ranked list.

---

## Project Structure

```text
llm-evaluation-benchmarking-framework/
│
├── data/
│   └── sample_questions.csv
│
├── reports/
│   ├── detailed_results.csv
│   └── summary_report.csv
│
├── src/
│   ├── main.py
│   ├── evaluator.py
│   └── metrics.py
│
├── requirements.txt
└── README.md
```

---

## Dataset Details

The input dataset is stored in:

```text
data/sample_questions.csv
```

The dataset contains the following columns:

```text
query
expected_ranked_answers
gpt_ranked_answers
claude_ranked_answers
gemini_ranked_answers
```

Each ranked answer list is separated using the pipe symbol:

```text
answer one|answer two|answer three
```

Example:

```text
retrieval augmented generation|using external documents|improves llm answers
```

---

## How to Run the Project

Follow these steps to run the project on your local system.

---

## Step 1: Open the Project in VS Code

Open VS Code and open this project folder:

```text
llm-evaluation-benchmarking-framework
```

---

## Step 2: Open Terminal in VS Code

In VS Code, click:

```text
Terminal → New Terminal
```

Make sure your terminal path looks like this:

```text
C:\Users\shaik\OneDrive\Desktop\Projects\llm-evaluation-benchmarking-framework
```

---

## Step 3: Create a Virtual Environment

Run this command:

```bash
python -m venv venv
```

This creates a separate Python environment for the project.

---

## Step 4: Activate the Virtual Environment

For Windows PowerShell, run:

```bash
.\venv\Scripts\activate
```

After activation, your terminal should show:

```text
(venv)
```

Example:

```text
(venv) PS C:\Users\shaik\OneDrive\Desktop\Projects\llm-evaluation-benchmarking-framework>
```

---

## Step 5: Install Required Packages

Run this command:

```bash
pip install -r requirements.txt
```

This installs all required Python packages such as pandas, numpy, and scikit-learn.

---

## Step 6: Run the Project

Run this command:

```bash
python src/main.py
```

---

## Step 7: Check the Output

After running the project, you should see output like this in the terminal:

```text
LLM Evaluation Completed Successfully!

Model Performance Summary:
    model  mrr    ndcg
0  Claude  1.0  1.0000
1     GPT  1.0  0.9839
2  Gemini  0.5  0.6309

Best Performing Model: Claude
MRR Score: 1.0
NDCG Score: 1.0

Reports saved in the reports folder:
- reports/detailed_results.csv
- reports/summary_report.csv
```

---

## Generated Reports

After running the project, two report files are generated inside the `reports` folder:

```text
reports/detailed_results.csv
reports/summary_report.csv
```

### detailed_results.csv

This file contains query-level evaluation results for each model.

It includes:

- Query
- Model name
- MRR score
- NDCG score

### summary_report.csv

This file contains the average performance score of each model.

Example:

```text
model,mrr,ndcg
Claude,1.0,1.0
GPT,1.0,0.9839
Gemini,0.5,0.6309
```

---

## Results Summary

Based on the sample benchmark dataset:

| Model | MRR | NDCG |
|---|---:|---:|
| Claude | 1.0 | 1.0 |
| GPT | 1.0 | 0.9839 |
| Gemini | 0.5 | 0.6309 |

Claude achieved the highest overall ranking performance in this sample evaluation.

---

## Key Features

- Compares GPT, Claude, and Gemini model outputs
- Evaluates response relevance using MRR
- Evaluates ranking quality using NDCG
- Uses a structured CSV-based evaluation dataset
- Generates detailed benchmark results
- Generates summary benchmark reports
- Helps reduce manual model comparison effort
- Supports faster model selection for enterprise LLM use cases

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- CSV
- MRR metric
- NDCG metric

---

## Files Description

### data/sample_questions.csv

Contains sample benchmark questions, expected answers, and model-generated ranked answers.

### src/metrics.py

Contains the metric calculation logic for:

- MRR
- NDCG
- Answer splitting and cleaning

### src/evaluator.py

Reads the dataset, evaluates each model, and calculates detailed and summary results.

### src/main.py

Main file used to run the complete project and generate reports.

### reports/detailed_results.csv

Stores detailed query-level evaluation results.

### reports/summary_report.csv

Stores model-level summary performance results.

### requirements.txt

Contains all required Python packages needed to run the project.

---

## Business Use Case

In real-world enterprise projects, multiple LLMs may be tested for the same task. This framework helps compare model performance using consistent evaluation metrics.

Instead of manually checking each model response, this project automatically calculates ranking scores and produces reports that help teams select the best-performing model faster.


## Author

Karishma Shaik