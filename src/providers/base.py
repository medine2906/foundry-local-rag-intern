from abc import ABC, abstractmethod


class Provider(ABC):
    """Embedding ve chat modeli sağlayan bir kaynağı soyutlar. Gerçek
    Foundry Local runtime'ı (FoundryProvider) ve runtime gerektirmeyen bir
    test/geliştirme kaynağı (MockProvider) bu arayüzü uygular."""

    @abstractmethod
    def embed(self, texts: list) -> list:
        """Metin listesini embedding vektörleri listesine çevirir."""
        raise NotImplementedError

    @abstractmethod
    def chat(self, system: str, user: str) -> str:
        """Sistem ve kullanıcı mesajı verildiğinde model cevabını döner."""
        raise NotImplementedError
