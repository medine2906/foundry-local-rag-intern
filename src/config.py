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
    "Sen sadece sana verilen bağlamdan yararlanarak soruları cevaplayan bir "
    "asistansın. Yalnızca aşağıdaki BAĞLAM içindeki bilgileri kullan, bağlamın "
    "dışına çıkma. Cevabı bağlamda bulamıyorsan uydurma; açıkça 'Bu konuda "
    "elimdeki belgelerde bilgi bulamadım.' de. Cevabında hangi kaynaktan "
    "yararlandığını (belge adını) belirt."
)
