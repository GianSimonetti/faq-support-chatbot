# FAQ Support Chatbot

FAQ Support Chatbot is an AI Engineering training project that explores retrieval-augmented generation for a customer support knowledge base. The current implementation loads Markdown FAQ documents, splits them into section-based chunks, creates local embeddings with Ollama, stores vectors in ChromaDB, and supports semantic and BM25 lexical retrieval. It combines both rankings through Reciprocal Rank Fusion (RRF) and uses the retrieved context to generate grounded answers with Ollama.

The project is under active development. It currently provides a local command-line RAG pipeline rather than a complete conversational application.

## Objective

The objective is to build a support assistant that can locate relevant information from a controlled FAQ knowledge base and generate answers grounded in the retrieved sections. The project is being developed incrementally to practice document ingestion, chunking, vector storage, hybrid retrieval, and local answer generation.

## Technologies

- Python 3.11
- Ollama with the `nomic-embed-text` embedding model and `llama3.2:3b` generation model
- ChromaDB for local vector persistence
- `rank-bm25` for lexical retrieval

Dependency versions are pinned in `requirements.txt` to the versions found in the development environment.

## Implemented Features

- Loading FAQ documents from Markdown files
- Splitting documents by level-two Markdown sections
- Preserving source and section metadata for each chunk
- Generating document and query embeddings through a local Ollama service
- Persisting embeddings and metadata in a local ChromaDB collection
- Retrieving the most relevant chunks by cosine distance
- Ranking lexical matches with BM25
- Combining semantic and lexical rankings with Reciprocal Rank Fusion
- Building a context from the highest-ranked FAQ sections
- Prompting Ollama to answer from retrieved context and include source chunk IDs
- Validating that generated citations are present and match retrieved chunk IDs
- Returning a fallback message when citation validation fails

The project does not yet expose an API or user interface.

## Project Structure

```text
faq-support-chatbot/
|-- app/
|   |-- embeddings.py       # Ollama embedding client
|   |-- generation.py       # Context construction and answer generation
|   |-- ingestion.py        # Document loading and section-based chunking
|   |-- hybrid_search.py    # Reciprocal Rank Fusion for hybrid retrieval
|   |-- lexical_search.py   # BM25 lexical retrieval
|   |-- retrieval.py        # Semantic retrieval
|   |-- validation.py       # Citation extraction and ID validation
|   `-- vector_store.py     # ChromaDB setup and document indexing
|-- data/                   # Markdown FAQ knowledge base
|-- .gitignore
|-- README.md
`-- requirements.txt
```

`chroma_data/` is created locally by ChromaDB and is intentionally excluded from version control.

## Installation

### Prerequisites

- Python 3.11 or a compatible version
- [Ollama](https://ollama.com/) installed and running locally

### Setup

1. Clone the repository and enter the project directory:

   ```bash
   git clone https://github.com/<your-username>/faq-support-chatbot.git
   cd faq-support-chatbot
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the Python dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Download the embedding and generation models:

   ```bash
   ollama pull nomic-embed-text
   ollama pull llama3.2:3b
   ```

## Running the Current Pipeline

Run commands from the repository root while Ollama is available locally.

1. Index the FAQ documents in ChromaDB:

   ```bash
   python -m app.vector_store
   ```

2. Run an interactive semantic search:

   ```bash
   python -m app.retrieval
   ```

3. Run an interactive lexical search:

   ```bash
   python -m app.lexical_search
   ```

4. Run an interactive hybrid search:

   ```bash
   python -m app.hybrid_search
   ```

5. Generate an answer from hybrid retrieval results:

   ```bash
   python -m app.generation
   ```

The first command creates the ignored `chroma_data/` directory. The search commands prompt for a query and print the retrieved chunks. Hybrid search combines semantic and lexical rankings through RRF. The generation command runs the complete `ask()` flow and prints either the generated answer or a fallback message when citation validation fails.

## Citation Validation

The validation step extracts bracketed citations from the generated answer and checks them against the IDs of the chunks returned by hybrid retrieval. A regular answer must include at least one citation, and every extracted citation must match a retrieved chunk ID. The exact no-information response defined in the prompt is accepted without a citation.

This is a structural validation only. It does not verify that a cited chunk supports a specific statement, that every statement has a citation, or that the generated answer is factually correct.

## Development Status

The project is in development as part of a progressive AI Engineering learning path. Document ingestion, section-based chunking, local embedding generation, ChromaDB indexing, semantic retrieval, BM25 lexical search, RRF-based hybrid search, local RAG answer generation, and structural citation validation are present. Automated tests, evaluation workflows, semantic citation verification, and an end-user interface are not implemented yet.

## Planned Work

- Add automated tests for ingestion and retrieval behavior
- Add retrieval evaluation cases and measurements
- Expose the completed pipeline through an application interface
