from pathlib import Path
import chromadb

from app.ingestion import load_documents, split_document
from app.embeddings import get_embedding

DB_PATH = Path(__file__).resolve().parent.parent / "chroma_data"

client = chromadb.PersistentClient(path=str(DB_PATH))

collection = client.get_or_create_collection(
    name="faq_documents",
    embedding_function=None,
    configuration={"hnsw": {"space": "cosine"}}
)


def index_documents():
    documents = load_documents()

    for document in documents:
        chunks = split_document(document)

        for chunk in chunks:
            embedding = get_embedding(f"search_document: {chunk['text']}")

            collection.upsert(
                ids=[chunk["id"]],
                documents=[chunk["text"]],
                embeddings=[embedding],
                metadatas=[chunk["metadata"]]
            )


if __name__ == "__main__":
    index_documents()
    print("Fragmentos almacenados:", collection.count())