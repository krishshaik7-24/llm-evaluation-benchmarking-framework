import pandas as pd
from metrics import split_answers, calculate_mrr, calculate_ndcg


def evaluate_models(input_file):
    """
    Reads the dataset, evaluates GPT, Claude, and Gemini,
    and returns detailed results plus summary scores.
    """
    data = pd.read_csv(input_file)

    model_columns = {
        "GPT": "gpt_ranked_answers",
        "Claude": "claude_ranked_answers",
        "Gemini": "gemini_ranked_answers"
    }

    detailed_results = []

    for _, row in data.iterrows():
        query = row["query"]
        expected_answers = split_answers(row["expected_ranked_answers"])

        for model_name, column_name in model_columns.items():
            model_answers = split_answers(row[column_name])

            mrr_score = calculate_mrr(expected_answers, model_answers)
            ndcg_score = calculate_ndcg(expected_answers, model_answers)

            detailed_results.append({
                "query": query,
                "model": model_name,
                "mrr": round(mrr_score, 4),
                "ndcg": round(ndcg_score, 4)
            })

    results_df = pd.DataFrame(detailed_results)

    summary_df = (
        results_df
        .groupby("model")[["mrr", "ndcg"]]
        .mean()
        .reset_index()
        .sort_values(by=["mrr", "ndcg"], ascending=False)
    )

    summary_df["mrr"] = summary_df["mrr"].round(4)
    summary_df["ndcg"] = summary_df["ndcg"].round(4)

    return results_df, summary_df