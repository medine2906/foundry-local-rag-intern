# Prompt Engineering (Basic Techniques for Q&A)

Finding the right document isn't enough on its own — how you present that
information to the model also determines the quality of the answer.
Chat Completion APIs have two basic roles: the system message tells the
model how to behave, while the user message carries the actual question.

Recommended ground rules for Q&A assistants:

- Tell the model to rely only on the given context.
- If the answer isn't in the context, the model should explicitly say "I
  don't know" instead of making something up.
- Where possible, the answer should state which source (document name) it
  used; this makes it easier for the user to verify the answer.

These rules are applied by writing them as clear instructions inside the
system prompt.
