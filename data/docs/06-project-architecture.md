# Project Architecture

This project is a local RAG Q&A assistant that runs on a single machine
and consists of four layers:

1. **Client interface**: where the user asks questions (in this project,
   a simple console/CLI interface, `python -m src.cli`).
2. **Pipeline layer**: takes the user's query and orchestrates the
   retrieval and generation steps (`src/qa.py`, `src/retrieval.py`).
3. **Data layer**: the SQLite database where document chunks and their
   embeddings are stored (`src/db.py`, `data/rag.db`).
4. **AI layer**: the embedding and chat models running on-device via
   Foundry Local (`src/providers/foundry_provider.py`).

The flow is as follows: the user's question is processed by a local
application, the relevant document chunks are found in the SQLite vector
store (vector search), the question together with the retrieved context
is sent to the local LLM via the Foundry Local SDK (context
augmentation), and the model's answer is returned to the user — all of
this happens without an internet connection.
