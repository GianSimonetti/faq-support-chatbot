from app.retrieval import semantic_search
from app.lexical_search import lexical_search


def reciprocal_rank_fusion(rankings: list[list[dict]], k: int = 60) -> list[dict]:
    fused_results = {}

    for ranking in rankings:
        for rank, doc in enumerate(ranking, start=1):
            doc_id = doc["id"]

            if doc_id not in fused_results:
                fused_results[doc_id] = {
                    "id": doc_id,
                    "text": doc["text"],
                    "metadata": doc["metadata"],
                    "score": 0.0
                }

            fused_results[doc_id]["score"] += 1 / (k + rank)

    results = list(fused_results.values())
    results.sort(key=lambda item: item["score"], reverse=True)

    return results


def hybrid_search(query: str, top_k: int = 3) -> list[dict]:
    semantic_results = semantic_search(query, top_k=5)
    lexical_results = lexical_search(query, top_k=5)

    results = reciprocal_rank_fusion([semantic_results, lexical_results])

    return results[:top_k]


if __name__ == "__main__":
    query = input("Ingrese su consulta: ")

    for document in hybrid_search(query):
        print(document)
