# Foundry Local RAG — Local Q&A Assistant

A fully **offline** RAG (Retrieval-Augmented Generation) document Q&A
assistant running on Microsoft Foundry Local. Answers questions from a
small document collection (`data/docs/`); no internet connection needed.

Reference: [Building Your First Local RAG Application with Foundry Local](https://techcommunity.microsoft.com/blog/azuredevcommunityblog/building-your-first-local-rag-application-with-foundry-local/4501968)

## Architecture

```
Question -> embed -> find the most relevant chunks in SQLite via cosine similarity (retrieval)
         -> the found context + question, together with the system prompt, are sent to the local LLM (augment)
         -> the model generates an answer, stays within the context, and says "I don't know" if it can't answer (generate)
```

- `src/chunking.py` — splits documents into paragraph-based chunks
- `src/db.py` — SQLite schema: chunk text + embedding (JSON)
- `src/ingest.py` — reads `data/docs/*.md`, chunks and embeds them, writes to the DB
- `src/retrieval.py` — embeds the query, returns the top-k chunks by cosine similarity
- `src/qa.py` — retrieval + prompt construction + model call
- `src/cli.py` — console question-and-answer loop
- `src/providers/` — the **Provider** abstraction for embedding/chat (see below)

### Provider abstraction

The `RAG_PROVIDER` environment variable selects between two providers:

- **`foundry`** (default): runs against the real Foundry Local runtime.
  This is the production/real-use mode.
- **`mock`**: a deterministic, rule-based provider for testing the
  pipeline end-to-end without a Foundry Local runtime installed. Not a
  real language model — for development/CI use only.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running with real Foundry Local

The Foundry Local runtime is officially supported on Windows and macOS.

1. Install Foundry Local (official instructions):
   [Get started with Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started)
2. Make sure `pip install -r requirements.txt` installed `foundry-local-sdk`
   and `openai`.
3. Set the models (optional, the defaults already work):
   ```bash
   export RAG_EMBEDDING_MODEL=qwen3-embedding-0.6b
   export RAG_CHAT_MODEL=phi-3.5-mini
   ```
4. Process the documents (ingestion):
   ```bash
   RAG_PROVIDER=foundry python -m src.ingest
   ```
5. Talk to the assistant:
   ```bash
   RAG_PROVIDER=foundry python -m src.cli
   ```

`FoundryLocalManager` automatically downloads the model on first use; an
internet connection is only needed for that one-time download —
afterward all inference runs on-device and offline.

## Quick trial with the mock provider (no runtime required)

You can also try the pipeline end-to-end without Foundry Local installed:

```bash
RAG_PROVIDER=mock python -m src.ingest
RAG_PROVIDER=mock python -m src.cli
```

## Tests

```bash
pytest tests/
```

## Adding your own documents

Just add `.md` files under `data/docs/` and re-run ingestion:

```bash
python -m src.ingest
```

## Environment variables

| Variable | Default | Description |
| --- | --- | --- |
| `RAG_PROVIDER` | `foundry` | `foundry` or `mock` |
| `RAG_EMBEDDING_MODEL` | `qwen3-embedding-0.6b` | Foundry Local embedding model |
| `RAG_CHAT_MODEL` | `phi-3.5-mini` | Foundry Local chat model |
| `RAG_DB_PATH` | `data/rag.db` | SQLite file path |
| `RAG_DOCS_DIR` | `data/docs` | Folder of source documents |
| `RAG_TOP_K` | `3` | Number of chunks returned by retrieval |
