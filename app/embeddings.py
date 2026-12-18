import ollama

EMBEDDING_MODEL = "nomic-embed-text"


def get_embedding(text: str) -> list[float]:
    # Callers add the task prefix expected by the embedding model.
    response = ollama.embed(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response["embeddings"][0]
