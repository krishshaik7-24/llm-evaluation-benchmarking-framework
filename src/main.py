import os
from evaluator import evaluate_models


def main():
    input_file = "data/sample_questions.csv"
    reports_folder = "reports"

    os.makedirs(reports_folder, exist_ok=True)

    detailed_results, summary_results = evaluate_models(input_file)

    detailed_output_path = os.path.join(reports_folder, "detailed_results.csv")
    summary_output_path = os.path.join(reports_folder, "summary_report.csv")

    detailed_results.to_csv(detailed_output_path, index=False)
    summary_results.to_csv(summary_output_path, index=False)

    print("\nLLM Evaluation Completed Successfully!")
    print("\nModel Performance Summary:")
    print(summary_results)

    best_model = summary_results.iloc[0]["model"]
    best_mrr = summary_results.iloc[0]["mrr"]
    best_ndcg = summary_results.iloc[0]["ndcg"]

    print(f"\nBest Performing Model: {best_model}")
    print(f"MRR Score: {best_mrr}")
    print(f"NDCG Score: {best_ndcg}")

    print("\nReports saved in the reports folder:")
    print("- reports/detailed_results.csv")
    print("- reports/summary_report.csv")


if __name__ == "__main__":
    main()