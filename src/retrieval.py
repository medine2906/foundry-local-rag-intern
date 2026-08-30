import numpy as np

from src import config, db


def cosine_similarity(a: list, b: list) -> float:
    a, b = np.array(a), np.array(b)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def get_top_chunks(query: str, provider, k: int = None, db_path: str = None) -> list:
    """Embeds the query, computes cosine similarity against every chunk in
    the DB, and returns the top k most relevant chunks. Brute-force is fine
    for small datasets (consistent with the design in the source document)."""
    k = k if k is not None else config.TOP_K

    chunks = db.fetch_all_chunks(db_path)
    if not chunks:
        return []

    [query_embedding] = provider.embed([query])

    scored = [
        {**chunk, "score": cosine_similarity(query_embedding, chunk["embedding"])}
        for chunk in chunks
    ]
    scored.sort(key=lambda c: c["score"], reverse=True)
    return scored[:k]
