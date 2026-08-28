from src import config
from src.retrieval import get_top_chunks


def _build_context_block(chunks: list) -> str:
    return "\n\n".join(f"[{chunk['source']}]\n{chunk['text']}" for chunk in chunks)


def build_user_message(chunks: list, question: str) -> str:
    return f"BAĞLAM:\n{_build_context_block(chunks)}\n\nSORU:\n{question}"


def answer_query(question: str, provider, k: int = None, db_path: str = None) -> dict:
    """Retrieval + augment + generate: soruyu retrieval ile ilgili parçalara
    bağlar, sistem promptuyla birlikte modele gönderir, cevabı ve kullanılan
    kaynakları döner."""
    chunks = get_top_chunks(question, provider, k=k, db_path=db_path)
    user_message = build_user_message(chunks, question)
    answer = provider.chat(config.SYSTEM_PROMPT, user_message)
    return {
        "answer": answer,
        "sources": [{"source": c["source"], "score": c["score"]} for c in chunks],
    }
