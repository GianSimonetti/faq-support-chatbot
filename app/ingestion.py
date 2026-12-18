from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_documents() -> list[dict]:
    documents = []

    for file_path in sorted(DATA_DIR.glob("*.md")):
        documents.append({
            "source": file_path.name,
            "text": file_path.read_text(encoding="utf-8")
        })

    return documents


def split_document(document: dict) -> list[dict]:
    chunks = []

    source = document["source"]
    sections = document["text"].split("\n## ")

    # The first element contains the document title rather than an FAQ section.
    for index, section in enumerate(sections[1:]):
        title, content = section.split("\n", 1)

        chunk = {
            "id": f"{source}_{index}",
            "text": f"{title}\n{content.strip()}",
            "metadata": {
                "source": source,
                "section": title
            }
        }

        chunks.append(chunk)

    return chunks


if __name__ == "__main__":
    documents = load_documents()

    for doc in documents:
        chunks = split_document(doc)

        for chunk in chunks:
            print(chunk)
