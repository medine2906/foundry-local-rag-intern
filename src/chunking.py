from src import config


def split_into_chunks(text: str, min_chars: int = None) -> list:
    """Belgeyi paragraf/başlık sınırlarına göre parçalara böler, ardından
    çok kısa parçaları birbirine ekleyerek en az `min_chars` karakterlik
    parçalar oluşturur (RAG için ~1-3 paragraflık parça hedeflenir)."""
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
