from app.hybrid_search import hybrid_search
from evaluation.golden_set import GOLDEN_SET


def evaluate_retrieval(top_k: int = 3):
    hits = 0
    total = 0
    precision_sum = 0.0
    recall_sum = 0.0
    rr_sum = 0.0

    for case in GOLDEN_SET:
        query = case["query"]
        expected_ids = case["expected_ids"]

        documents = hybrid_search(query, top_k=top_k)
        retrieved_ids = [doc["id"] for doc in documents]

        if not expected_ids:
            print(f"{query} | Sin fuente esperada: {retrieved_ids}")
            continue

        relevant_count = sum(
            doc_id in expected_ids for doc_id in retrieved_ids
        )

        hits += int(relevant_count > 0)
        precision_sum += relevant_count / top_k
        recall_sum += relevant_count / len(expected_ids)

        for rank, doc_id in enumerate(retrieved_ids, start=1):
            if doc_id in expected_ids:
                rr_sum += 1 / rank
                break

        total += 1

    print(f"Hit@{top_k}: {hits / total:.2%}")
    print(f"Precision@{top_k}: {precision_sum / total:.2%}")
    print(f"Recall@{top_k}: {recall_sum / total:.2%}")
    print(f"MRR: {rr_sum / total:.4f}")


if __name__ == "__main__":
    for k in [1, 2, 3]:
        print(f"\nEvaluación con top_k={k}")
        evaluate_retrieval(top_k=k)