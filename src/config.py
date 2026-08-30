import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAG_PROVIDER = os.environ.get("RAG_PROVIDER", "foundry")

DB_PATH = os.environ.get("RAG_DB_PATH", os.path.join(_ROOT, "data", "rag.db"))
DOCS_DIR = os.environ.get("RAG_DOCS_DIR", os.path.join(_ROOT, "data", "docs"))

EMBEDDING_MODEL = os.environ.get("RAG_EMBEDDING_MODEL", "qwen3-embedding-0.6b")
CHAT_MODEL = os.environ.get("RAG_CHAT_MODEL", "phi-3.5-mini")

TOP_K = int(os.environ.get("RAG_TOP_K", "3"))
CHUNK_MIN_CHARS = 200

SYSTEM_PROMPT = (
    "You are an assistant that answers questions using only the context "
    "provided to you. Use only the information in the CONTEXT below, do not "
    "go beyond it. If you cannot find the answer in the context, do not make "
    "it up; explicitly say 'I could not find information about this in my "
    "documents.' State which source (document name) you used in your answer."
)
