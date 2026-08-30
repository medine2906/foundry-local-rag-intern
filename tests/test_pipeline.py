import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src import ingest, qa
from src.providers.mock_provider import MockProvider

DOCS = {
    "sqlite.md": (
        "What is SQLite\n\n"
        "SQLite is a serverless, self-contained SQL database engine stored "
        "in a single file. It is ideal for local storage because it needs "
        "no separate server process and runs the same way across "
        "platforms. This extra padding text ensures the chunk reaches the "
        "minimum length so the chunking logic produces a proper chunk and "
        "the test stays realistic."
    ),
    "foundry.md": (
        "What is Foundry Local\n\n"
        "Foundry Local is Microsoft's local AI solution that lets you run "
        "large language models entirely on your own computer without "
        "needing the internet. It automatically downloads models and runs "
        "them on CPU or NPU, so no cloud account is required."
    ),
}


def _write_docs(docs_dir):
    for filename, content in DOCS.items():
        with open(os.path.join(docs_dir, filename), "w", encoding="utf-8") as f:
            f.write(content)


def test_ingest_and_answer_relevant_question():
    with tempfile.TemporaryDirectory() as tmp:
        docs_dir = os.path.join(tmp, "docs")
        os.makedirs(docs_dir)
        _write_docs(docs_dir)
        db_path = os.path.join(tmp, "rag.db")
        provider = MockProvider()

        chunk_count = ingest.run(docs_dir=docs_dir, db_path=db_path, provider=provider)
        assert chunk_count > 0

        result = qa.answer_query(
            "Does SQLite require a server?", provider, db_path=db_path
        )

        assert "could not find" not in result["answer"].lower()
        assert result["sources"]
        assert result["sources"][0]["source"] == "sqlite.md"


def test_answer_falls_back_when_db_empty():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "rag.db")
        provider = MockProvider()
        from src import db as db_module

        db_module.init_db(db_path)

        result = qa.answer_query("An unrelated question?", provider, db_path=db_path)

        assert "could not find" in result["answer"].lower()
        assert result["sources"] == []
