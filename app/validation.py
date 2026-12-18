import re

def extract_citations(answer: str) -> list[str]:
    return re.findall(r"\[([^\[\]]+)\]", answer)

def get_valid_ids(documents: list[dict]) -> list[str]:
    valid_ids = []

    for doc in documents:
        valid_ids.append(doc["id"])

    return valid_ids

def validate_citations(answer: str, documents: list[dict]) -> bool:
    if answer.strip() == "No dispongo de información suficiente.":
        return True

    valid_ids = get_valid_ids(documents)
    citations = extract_citations(answer)

    if not citations:
        return False

    for citation in citations:
        if citation not in valid_ids:
            return False

    return True

if __name__ == "__main__":
    from app.hybrid_search import hybrid_search

    documents = hybrid_search("¿Qué tarjetas aceptan?")

    answer = "Se aceptan tarjetas de crédito. [payments.md_0]"
    print(validate_citations(answer, documents))

    answer = "Se aceptan tarjetas de crédito. [payments.md_99]"
    print(validate_citations(answer, documents))