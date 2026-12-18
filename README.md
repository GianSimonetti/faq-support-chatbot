# FAQ Support Chatbot

FAQ Support Chatbot is an AI Engineering training project that explores retrieval techniques for a customer support knowledge base. The current implementation loads Markdown FAQ documents, splits them into section-based chunks, creates local embeddings with Ollama, stores vectors in ChromaDB, and retrieves semantically related sections. It also prepares a tokenized corpus for BM25 lexical retrieval.

The project is under active development. It currently provides the retrieval foundation rather than a complete conversational application.

## Objective

The objective is to build a support assistant that can locate relevant information from a controlled FAQ knowledge base. The project is being developed incrementally to practice document ingestion, chunking, vector storage, semantic search, and lexical retrieval.

## Technologies

- Python 3.11
- Ollama with the `nomic-embed-text` model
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
- Tokenizing the corpus, removing a small Spanish stop-word set, and initializing a BM25 index

The project does not yet generate conversational answers or expose an API or user interface.

## Project Structure

```text
faq-support-chatbot/
|-- app/
|   |-- embeddings.py       # Ollama embedding client
|   |-- ingestion.py        # Document loading and section-based chunking
|   |-- lexical_search.py   # Tokenization and BM25 corpus preparation
|   |-- retrieval.py        # Semantic retrieval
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

4. Download the embedding model:

   ```bash
   ollama pull nomic-embed-text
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

The first command creates the ignored `chroma_data/` directory. The second command prompts for a query and prints the retrieved chunks with their metadata and cosine distances.

The BM25 module currently prepares its corpus and index when imported; it does not yet provide a command-line search flow.

## Development Status

The project is in development as part of a progressive AI Engineering learning path. Document ingestion, section-based chunking, local embedding generation, ChromaDB indexing, semantic retrieval, and the initial BM25 corpus are present. Automated tests, evaluation workflows, response generation, and an end-user interface are not implemented yet.

## Planned Work

- Add a callable BM25 search flow
- Explore combined semantic and lexical retrieval
- Add automated tests for ingestion and retrieval behavior
- Add retrieval evaluation cases and measurements
- Add answer generation grounded in retrieved FAQ sections
- Expose the completed pipeline through an application interface
