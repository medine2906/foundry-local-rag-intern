from src import config, db
from src.providers import get_provider
from src.qa import answer_query


def main():
    if db.count_chunks() == 0:
        print(
            "The database is empty. Run ingestion first:\n"
            "  python -m src.ingest\n"
        )
        return

    provider = get_provider()
    print(f"Foundry Local RAG Assistant (provider: {config.RAG_PROVIDER})")
    print("Type your question. To quit, leave it blank and press Enter, or type 'exit'.\n")

    while True:
        try:
            question = input("Question> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not question or question.lower() in {"exit", "quit"}:
            break

        result = answer_query(question, provider)
        print(f"\nAnswer: {result['answer']}")
        if result["sources"]:
            sources = ", ".join(
                f"{s['source']} ({s['score']:.2f})" for s in result["sources"]
            )
            print(f"Sources: {sources}")
        print()


if __name__ == "__main__":
    main()
