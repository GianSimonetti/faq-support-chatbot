from app.vector_store import collection
from app.embeddings import get_embedding


def semantic_search(query: str, top_k: int = 3,max_distance: float = 0.4) -> list[dict]:
    query_embedding = get_embedding(f"search_query: {query}")

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    documents = []

    for chunk_id, text, distance, metadata in zip(
        results["ids"][0],
        results["documents"][0],
        results["distances"][0],
        results["metadatas"][0]
    ):
        if distance > max_distance:
            continue

        documents.append({
            "id": chunk_id,
            "text": text,
            "distance": distance,
            "metadata": metadata
        })

    return documents


if __name__ == "__main__":
    query = input("Ingrese su consulta: ")

    for document in semantic_search(query):
        print(document)