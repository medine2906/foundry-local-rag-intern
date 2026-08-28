import re
import zlib

from src.providers.base import Provider

_WORD_RE = re.compile(r"[a-zA-ZçğıöşüÇĞİÖŞÜ0-9]+")
_EMBED_DIM = 256


def _tokenize(text: str) -> set:
    return {w.lower() for w in _WORD_RE.findall(text)}


def _hash_embed(text: str) -> list:
    """Basit, deterministik "hashing trick" embedding'i: gerçek bir model
    olmadan da anlamsal olarak *benzer kelimeleri paylaşan* metinlerin
    birbirine yakın vektörler üretmesini sağlar. zlib.crc32 kullanılır
    (Python'un dahili `hash()`'i process başına rastgele tuzlandığından,
    ayrı süreçlerde çalışan ingest/cli arasında tutarsız sonuç verirdi)."""
    vector = [0.0] * _EMBED_DIM
    for word in _tokenize(text):
        idx = zlib.crc32(word.encode("utf-8")) % _EMBED_DIM
        vector[idx] += 1.0
    norm = sum(v * v for v in vector) ** 0.5
    if norm > 0:
        vector = [v / norm for v in vector]
    return vector


class MockProvider(Provider):
    """Foundry Local runtime'ı olmadan RAG pipeline'ını uçtan uca test etmek
    için deterministik, kural tabanlı bir sağlayıcı. Gerçek bir LLM DEĞİLDİR:
    `chat()`, qa.py'nin ürettiği "BAĞLAM: ... SORU: ..." formatındaki mesajı
    ayrıştırır ve bağlam içinden soruyla en çok kelime paylaşan cümleyi
    döner; bağlam boşsa ya da örtüşme yoksa "bilmiyorum" fallback'ini verir.
    """

    def embed(self, texts: list) -> list:
        return [_hash_embed(text) for text in texts]

    def chat(self, system: str, user: str) -> str:
        context, question = self._parse(user)
        if not context.strip():
            return "Bu konuda elimdeki belgelerde bilgi bulamadım."

        question_words = _tokenize(question)
        best_sentence, best_source, best_score = None, None, 0

        for block in context.split("\n\n"):
            block = block.strip()
            if not block:
                continue
            source, _, body = block.partition("]\n")
            source = source.lstrip("[")
            for sentence in re.split(r"(?<=[.!?])\s+", body):
                sentence = sentence.strip()
                if not sentence:
                    continue
                score = len(question_words & _tokenize(sentence))
                if score > best_score:
                    best_sentence, best_source, best_score = sentence, source, score

        if not best_sentence:
            return "Bu konuda elimdeki belgelerde bilgi bulamadım."
        return f"{best_sentence} (Kaynak: {best_source})"

    @staticmethod
    def _parse(user: str):
        context_part, _, question = user.partition("SORU:")
        context = context_part.partition("BAĞLAM:")[2] if "BAĞLAM:" in context_part else ""
        return context.strip(), question.strip()
