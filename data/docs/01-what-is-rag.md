# What Is RAG (Retrieval-Augmented Generation)?

RAG is an AI design pattern: first you **retrieve** relevant information
from a set of documents, then you **augment** the model's input prompt
with that information, and finally you ask the model to **generate** an
answer.

This grounds the model's answers in your own data: hallucination
(made-up information) is reduced, and you gain the ability to cite
sources, because embedding-based semantic search is combined with a large
language model.

RAG is especially useful for custom Q&A assistants: when you ask a
general-purpose language model a question specific to your company or
project, the risk of getting a wrong answer is high; RAG reduces this
risk by finding the right document and giving it to the model as context.
