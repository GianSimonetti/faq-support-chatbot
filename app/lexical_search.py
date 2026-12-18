import re
from rank_bm25 import BM25Okapi

from app.ingestion import load_documents, split_document


STOP_WORDS = {
    "el", "la", "los", "las",
    "un", "una", "unos", "unas",
    "de", "del", "en", "por",
    "para", "con", "y", "o",
    "se", "al", "a", "que"
}


def tokenize(text: str) -> list[str]:
    tokens = re.findall(r"\w+(?:-\w+)*", text.lower())

    return [token for token in tokens if token not in STOP_WORDS]

def build_corpus() -> list[dict]:
    chunks = []

    for document in load_documents():
        chunks.extend(split_document(document))

    return chunks

chunks = build_corpus()

tokenized_chunks = [tokenize(chunk["text"]) for chunk in chunks]

bm25 = BM25Okapi(tokenized_chunks)