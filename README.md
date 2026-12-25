# Basic RAG with LangChain, OpenAI, and Pinecone

A small Python project demonstrating a retrieval-augmented generation (RAG) workflow. It creates a Pinecone vector index, embeds and stores text chunks from a local file, then compares a normal chat response with two retrieval-based approaches: a manually assembled chain and a LangChain Expression Language (LCEL) chain.

## How it works

1. `create_index.py` creates a dense Pinecone index.
2. `ingestion.py` reads `data/medim-blog-posts.txt`, splits it into 1,000-character chunks with no overlap, creates OpenAI embeddings, and stores the chunks in Pinecone.
3. `main.py` retrieves the three most relevant chunks for a question and sends them to a chat model. It prints a direct LLM response, a manual retrieval-chain response, and an LCEL response for comparison.

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key
- A Pinecone API key and permission to create and delete indexes

## Setup

From the project root, install the locked dependencies:

```bash
uv sync
```

Create a `.env` file in the project root with your own credentials and an index name:

```dotenv
OPENAI_API_KEY=your-openai-api-key
PINECONE_API_KEY=your-pinecone-api-key
INDEX_NAME=basic-rag
```

Keep `.env` private; do not commit real API keys.

## Run the workflow

Run these commands from the project root, in order:

```bash
uv run python create_index.py
uv run python ingestion.py
uv run python main.py
```

`main.py` currently uses a hard-coded question (`what is Pinecone in machine learning?`) and the chat model configured in the source. To use a different question or a model available to your OpenAI account, update `main.py`.

## Important: index creation is destructive

`create_index.py` **deletes the existing Pinecone index with the configured `INDEX_NAME` before recreating it**. Use a disposable index name and confirm the value in `.env` before running the script. The index is configured for dense vectors with dimension `1536`, cosine similarity, and AWS `us-east-1`; the dimension must match the embedding model.

OpenAI embedding and chat requests, as well as Pinecone usage, may incur charges.

## Project files

| File | Purpose |
| --- | --- |
| `create_index.py` | Deletes and creates the configured Pinecone index. |
| `ingestion.py` | Reads the source text, splits it, embeds the chunks, and writes them to Pinecone. |
| `main.py` | Runs a direct LLM baseline and two RAG implementations. |
| `data/medim-blog-posts.txt` | Text source ingested into the vector index. |
| `pyproject.toml`, `uv.lock` | Project dependencies and reproducible dependency lock. |