# Embeddings and Vector Search

An embedding represents the meaning of a piece of text as a numeric
vector. Texts that are similar in meaning end up with embedding vectors
that are close together, which is what makes "semantic search" possible.

In RAG systems, an embedding model is used to convert document chunks
into vectors that are stored in a vector store. The user's question is
converted into a vector with the same embedding model; then **cosine
similarity** is computed between the query vector and the document
vectors in the store to find the most relevant chunks.

For small datasets (up to a few hundred chunks), loading all embeddings
into memory and computing brute-force cosine similarity is entirely
sufficient; larger datasets may need dedicated vector databases or SQL
extensions.
