from src import config


def split_into_chunks(text: str, min_chars: int = None) -> list:
    """Splits a document into chunks along paragraph/heading boundaries, then
    merges chunks that are too short so each chunk has at least `min_chars`
    characters (RAG typically targets ~1-3 paragraphs per chunk)."""
    min_chars = min_chars if min_chars is not None else config.CHUNK_MIN_CHARS

    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    chunks = []
    buffer = ""
    for paragraph in paragraphs:
        buffer = f"{buffer}\n\n{paragraph}".strip() if buffer else paragraph
        if len(buffer) >= min_chars:
            chunks.append(buffer)
            buffer = ""
    if buffer:
        if chunks:
            chunks[-1] = f"{chunks[-1]}\n\n{buffer}"
        else:
            chunks.append(buffer)
    return chunks
