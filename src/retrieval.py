import numpy as np

from src import config, db


def cosine_similarity(a: list, b: list) -> float:
    a, b = np.array(a), np.array(b)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return 0.0
    return float(np.dot(a, b) / denom)


def get_top_chunks(query: str, provider, k: int = None, db_path: str = None) -> list:
    """Sorguyu embed eder, DB'deki tüm parçalarla kosinüs benzerliğini
    hesaplar ve en alakalı k parçayı döner. Küçük veri setleri için
    brute-force yeterlidir (dokümandaki tasarımla tutarlı)."""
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
