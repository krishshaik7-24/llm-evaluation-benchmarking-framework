import numpy as np


def split_answers(answer_text):
    """
    Converts a pipe-separated answer string into a clean list.
    Example: "answer one|answer two" -> ["answer one", "answer two"]
    """
    if not isinstance(answer_text, str):
        return []

    return [item.strip().lower() for item in answer_text.split("|") if item.strip()]


def calculate_mrr(expected_answers, model_answers):
    """
    MRR checks how quickly the model returns the first correct/relevant answer.
    Higher score is better.
    """
    expected_set = set(expected_answers)

    for rank_position, answer in enumerate(model_answers, start=1):
        if answer in expected_set:
            return 1 / rank_position

    return 0


def calculate_ndcg(expected_answers, model_answers):
    """
    NDCG checks ranking quality.
    It gives more value when relevant answers appear near the top.
    Higher score is better.
    """
    expected_set = set(expected_answers)
    relevance_scores = []

    for answer in model_answers:
        relevance_scores.append(1 if answer in expected_set else 0)

    dcg_score = 0
    for index, relevance in enumerate(relevance_scores, start=1):
        dcg_score += relevance / np.log2(index + 1)

    ideal_relevance = sorted(relevance_scores, reverse=True)

    ideal_dcg_score = 0
    for index, relevance in enumerate(ideal_relevance, start=1):
        ideal_dcg_score += relevance / np.log2(index + 1)

    if ideal_dcg_score == 0:
        return 0

    return dcg_score / ideal_dcg_score