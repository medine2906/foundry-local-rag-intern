import glob
import os

from src import config, db
from src.chunking import split_into_chunks
from src.providers import get_provider


def load_documents(docs_dir: str = None) -> list:
    docs_dir = docs_dir or config.DOCS_DIR
    paths = sorted(glob.glob(os.path.join(docs_dir, "*.md")))
    documents = []
    for path in paths:
        with open(path, encoding="utf-8") as f:
            documents.append({"source": os.path.basename(path), "text": f.read()})
    return documents


def run(docs_dir: str = None, db_path: str = None, provider=None) -> int:
    provider = provider or get_provider()
    documents = load_documents(docs_dir)

    db.init_db(db_path)
    db.clear_chunks(db_path)

    total_chunks = 0
    for doc in documents:
        chunks = split_into_chunks(doc["text"])
        if not chunks:
            continue
        embeddings = provider.embed(chunks)
        for text, embedding in zip(chunks, embeddings):
            db.insert_chunk(doc["source"], text, embedding, db_path)
        total_chunks += len(chunks)

    return total_chunks


if __name__ == "__main__":
    count = run()
    print(f"Ingestion complete: {len(load_documents())} document(s), {count} chunk(s) "
          f"written to '{config.DB_PATH}'.")
