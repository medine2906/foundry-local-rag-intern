# What Is Microsoft Foundry Local?

Foundry Local is Microsoft's end-to-end solution for running large
language models entirely on a user's own device. It provides a
lightweight runtime and SDK along with a curated catalog of optimized
models.

No cloud account or GPU is required: Foundry Local automatically
downloads and manages models and runs inference with CPU/NPU
acceleration, so apps can deliver local, offline AI with zero network
calls.

Foundry Local can run on Windows, macOS, and (experimentally) Linux. It
provides an official Python SDK (`foundry-local-sdk`); with this SDK a
model is downloaded and started, and becomes accessible through an
OpenAI-compatible local HTTP endpoint.
