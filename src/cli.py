from src import config, db
from src.providers import get_provider
from src.qa import answer_query


def main():
    if db.count_chunks() == 0:
        print(
            "Veritabanı boş. Önce ingestion çalıştırın:\n"
            "  python -m src.ingest\n"
        )
        return

    provider = get_provider()
    print(f"Foundry Local RAG Asistanı (provider: {config.RAG_PROVIDER})")
    print("Sorunuzu yazın, çıkmak için boş bırakıp Enter'a basın ya da 'exit' yazın.\n")

    while True:
        try:
            question = input("Soru> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not question or question.lower() in {"exit", "quit", "çık"}:
            break

        result = answer_query(question, provider)
        print(f"\nCevap: {result['answer']}")
        if result["sources"]:
            sources = ", ".join(
                f"{s['source']} ({s['score']:.2f})" for s in result["sources"]
            )
            print(f"Kaynaklar: {sources}")
        print()


if __name__ == "__main__":
    main()
