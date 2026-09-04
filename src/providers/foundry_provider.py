from src.providers.base import Provider


class FoundryProvider(Provider):
    """Provides embedding and chat via the real Microsoft Foundry Local
    runtime, using the official `foundry-local-sdk` (>=1.2, the
    "control-plane" SDK generation matching current `foundry` CLI
    releases). The `foundry` CLI must be installed and on PATH (see README
    "Running with real Foundry Local").

    Flow: initialize a FoundryLocalManager singleton, look up each model
    alias in the catalog, download/load it if needed, and get an
    OpenAI-compatible chat/embedding client backed by the local runtime.
    """

    _APP_NAME = "foundry-local-rag-intern"

    def __init__(self, embedding_model: str, chat_model: str):
        from foundry_local_sdk import Configuration, FoundryLocalManager

        if FoundryLocalManager.instance is None:
            FoundryLocalManager.initialize(Configuration(app_name=self._APP_NAME))
        manager = FoundryLocalManager.instance

        self._embed_model = self._load_model(manager, embedding_model)
        self._chat_model = self._load_model(manager, chat_model)

        self._embed_client = self._embed_model.get_embedding_client()
        self._chat_client = self._chat_model.get_chat_client()

    @staticmethod
    def _load_model(manager, alias: str):
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model '{alias}' was not found in the Foundry Local catalog.")
        if not model.is_cached:
            model.download()
        model.load()
        return model

    def embed(self, texts: list) -> list:
        response = self._embed_client.generate_embeddings(texts)
        return [item.embedding for item in response.data]

    def chat(self, system: str, user: str) -> str:
        completion = self._chat_client.complete_chat(
            [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ]
        )
        return completion.choices[0].message.content
