import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src import ingest, qa
from src.providers.mock_provider import MockProvider

DOCS = {
    "sqlite.md": (
        "SQLite Nedir\n\n"
        "SQLite, sunucu gerektirmeyen, tek dosyadan oluşan serbest bir SQL "
        "veritabanı motorudur. Yerel veri saklamak için idealdir çünkü ayrı "
        "bir sunucu süreci gerekmez ve platformlar arası çalışır. "
        "Ekstra dolgu metni ekleyerek parçanın minimum uzunluğa ulaşmasını "
        "sağlıyoruz ki chunking mantığı düzgün bir parça oluştursun ve test "
        "gerçekçi kalsın."
    ),
    "foundry.md": (
        "Foundry Local Nedir\n\n"
        "Foundry Local, büyük dil modellerini kullanıcının kendi "
        "bilgisayarında, internete ihtiyaç duymadan çalıştırmayı sağlayan "
        "Microsoft'un yerel yapay zeka çözümüdür. Modelleri otomatik "
        "indirir ve CPU veya NPU ile çalıştırır, bulut hesabı gerekmez."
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
            "SQLite sunucu gerektirir mi?", provider, db_path=db_path
        )

        assert "bulamadım" not in result["answer"].lower()
        assert result["sources"]
        assert result["sources"][0]["source"] == "sqlite.md"


def test_answer_falls_back_when_db_empty():
    with tempfile.TemporaryDirectory() as tmp:
        db_path = os.path.join(tmp, "rag.db")
        provider = MockProvider()
        from src import db as db_module

        db_module.init_db(db_path)

        result = qa.answer_query("Alakasız bir soru?", provider, db_path=db_path)

        assert "bulamadım" in result["answer"].lower()
        assert result["sources"] == []
