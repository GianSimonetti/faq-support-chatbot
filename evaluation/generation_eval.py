from app.generation import ask
from app.validation import extract_citations
from evaluation.golden_set import GOLDEN_SET


def evaluate_generation():
    correct_answers = 0
    correct_citations = 0
    total = 0

    for case in GOLDEN_SET:
        query = case["query"]
        expected_terms = case["expected_terms"]
        expected_ids = case["expected_ids"]

        answer = ask(query)
        citations = extract_citations(answer)

        if not expected_ids:
            print(f"\nConsulta: {query}")
            print(f"Abstención: {answer}")
            continue

        terms_ok = all(
            term.lower() in answer.lower()
            for term in expected_terms
        )

        citations_ok = (
            set(citations) == set(expected_ids)
        )

        correct_answers += int(terms_ok)
        correct_citations += int(citations_ok)
        total += 1

        print(f"\nConsulta: {query}")
        print(f"Respuesta: {answer}")
        print(f"Términos correctos: {terms_ok}")
        print(f"Citas correctas: {citations_ok}")

    print(f"\nKeyword Accuracy: {correct_answers / total:.2%}")
    print(f"Citation Accuracy: {correct_citations / total:.2%}")


if __name__ == "__main__":
    evaluate_generation()