from src import config
from src.providers.base import Provider


def get_provider(name: str = None) -> Provider:
    name = (name or config.RAG_PROVIDER).lower()

    if name == "mock":
        from src.providers.mock_provider import MockProvider

        return MockProvider()

    if name == "foundry":
        from src.providers.foundry_provider import FoundryProvider

        return FoundryProvider(
            embedding_model=config.EMBEDDING_MODEL,
            chat_model=config.CHAT_MODEL,
        )

    raise ValueError(f"Bilinmeyen RAG_PROVIDER: {name!r} (foundry|mock)")
