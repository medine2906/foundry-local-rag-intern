# Local Storage with SQLite

SQLite is a serverless, self-contained SQL database engine stored in a
single file, and it is the most widely deployed database engine in the
world.

Its advantages — no separate server process, cross-platform support, and
simple integration — make it ideal for local data storage.

In this project, SQLite is used to store the text of document chunks
along with their embedding vectors: each row holds a source document
name, a text chunk, and its embedding vector serialized as JSON. During
retrieval, this table is read in full and compared against the query
vector.
