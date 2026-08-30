import re
import zlib

from src.providers.base import Provider

_WORD_RE = re.compile(r"[a-zA-Z0-9]+")
_EMBED_DIM = 256


def _tokenize(text: str) -> set:
    return {w.lower() for w in _WORD_RE.findall(text)}


def _hash_embed(text: str) -> list:
    """A simple, deterministic "hashing trick" embedding: without a real
    model, it still produces vectors that are close together for texts that
    share similar words. Uses zlib.crc32 (Python's built-in `hash()` is
    salted per process, which would give inconsistent results between the
    separate ingest/cli processes)."""
    vector = [0.0] * _EMBED_DIM
    for word in _tokenize(text):
        idx = zlib.crc32(word.encode("utf-8")) % _EMBED_DIM
        vector[idx] += 1.0
    norm = sum(v * v for v in vector) ** 0.5
    if norm > 0:
        vector = [v / norm for v in vector]
    return vector


class MockProvider(Provider):
    """A deterministic, rule-based provider for testing the RAG pipeline
    end-to-end without a Foundry Local runtime. It is NOT a real LLM:
    `chat()` parses the "CONTEXT: ... QUESTION: ..." formatted message
    produced by qa.py and returns the sentence from the context that shares
    the most words with the question; if the context is empty or there is
    no overlap, it returns the "I don't know" fallback.
    """

    def embed(self, texts: list) -> list:
        return [_hash_embed(text) for text in texts]

    def chat(self, system: str, user: str) -> str:
        context, question = self._parse(user)
        if not context.strip():
            return "I could not find information about this in my documents."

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
            return "I could not find information about this in my documents."
        return f"{best_sentence} (Source: {best_source})"

    @staticmethod
    def _parse(user: str):
        context_part, _, question = user.partition("QUESTION:")
        context = context_part.partition("CONTEXT:")[2] if "CONTEXT:" in context_part else ""
        return context.strip(), question.strip()
