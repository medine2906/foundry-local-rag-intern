from src.providers.base import Provider


class FoundryProvider(Provider):
    """Provides embedding and chat via the real Microsoft Foundry Local
    runtime. The `foundry` service must be installed and running on the
    machine (see README "Running with real Foundry Local").

    Foundry Local exposes an OpenAI-compatible local HTTP endpoint; here we
    use the official SDK's (`foundry-local-sdk`) FoundryLocalManager class to
    locate that endpoint and talk to it with the `openai` client — the same
    pattern used in Microsoft's "Build a RAG application" tutorial.
    """

    def __init__(self, embedding_model: str, chat_model: str):
        from foundry_local import FoundryLocalManager
        import openai

        self._embed_manager = FoundryLocalManager(embedding_model)
        self._chat_manager = (
            self._embed_manager
            if embedding_model == chat_model
            else FoundryLocalManager(chat_model)
        )

        self._embed_model_id = self._embed_manager.get_model_info(
            embedding_model, raise_on_not_found=True
        ).id
        self._chat_model_id = self._chat_manager.get_model_info(
            chat_model, raise_on_not_found=True
        ).id

        self._embed_client = openai.OpenAI(
            base_url=self._embed_manager.endpoint,
            api_key=self._embed_manager.api_key,
        )
        self._chat_client = openai.OpenAI(
            base_url=self._chat_manager.endpoint,
            api_key=self._chat_manager.api_key,
        )

    def embed(self, texts: list) -> list:
        response = self._embed_client.embeddings.create(
            model=self._embed_model_id, input=texts
        )
        return [item.embedding for item in response.data]

    def chat(self, system: str, user: str) -> str:
        response = self._chat_client.chat.completions.create(
            model=self._chat_model_id,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
        )
        return response.choices[0].message.content
