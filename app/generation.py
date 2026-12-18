import ollama
from app.validation import validate_citations

from app.hybrid_search import hybrid_search

LLM_MODEL = "llama3.2:3b"


def build_context(documents: list[dict]) -> str:
    fragments = []

    for doc in documents:
        fragment = f"[{doc['id']}]\n{doc['text']}"
        fragments.append(fragment)

    return "\n\n".join(fragments)


def generate_answer(query: str, context: str) -> str:
    prompt = f"""
    Sos un asistente de atención al cliente.

    Reglas:
    - Respondé directamente la pregunta utilizando el contexto.
    - Ignorá los fragmentos que no estén relacionados con la pregunta.
    - Si disponés de información parcial, respondé con lo que sabés.
    - No inventes información.
    - Si no existe información relevante, respondé exactamente: No dispongo de información suficiente.
    - Incluí el ID de la fuente utilizada entre corchetes.

    Contexto:
    {context}

    Pregunta:
    {query}

    Respuesta:
    """

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0}
    )

    return response["message"]["content"]

def ask(query: str) -> str:
    documents = hybrid_search(query)
    context = build_context(documents)
    answer = generate_answer(query, context)

    if not validate_citations(answer, documents):
        return "No dispongo de información suficiente para dar una respuesta respaldada."

    return answer


if __name__ == "__main__":
    query = input("Ingrese su consulta: ")
    print(ask(query))
