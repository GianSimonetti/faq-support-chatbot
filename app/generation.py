import ollama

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
    - Si no existe información relevante, indicá que no disponés de ella.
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


if __name__ == "__main__":
    query = input("Ingrese su consulta: ")

    documents = hybrid_search(query)
    context = build_context(documents)
    print(context)
    print("\n")
    answer = generate_answer(query, context)

    print(answer)
