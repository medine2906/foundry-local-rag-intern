from abc import ABC, abstractmethod


class Provider(ABC):
    """Abstracts a source of embedding and chat models. Both the real
    Foundry Local runtime (FoundryProvider) and a runtime-free test/dev
    source (MockProvider) implement this interface."""

    @abstractmethod
    def embed(self, texts: list) -> list:
        """Converts a list of texts into a list of embedding vectors."""
        raise NotImplementedError

    @abstractmethod
    def chat(self, system: str, user: str) -> str:
        """Given a system and user message, returns the model's answer."""
        raise NotImplementedError
