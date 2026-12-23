# LangChain Projects

A collection of focused Python examples for learning LangChain and agent
tool-calling patterns. Each branch contains one or more independent examples,
with dependencies and setup instructions specific to that branch.

## Branches

| Branch | Description |
| --- | --- |
| [`hello-world`](https://github.com/Kesigan/langchain-projects/tree/hello-world) | Summarizes text with a local Ollama model and lists models available through the Groq API. |
| [`search-agent`](https://github.com/Kesigan/langchain-projects/tree/search-agent) | Uses an OpenAI chat model, Tavily Search, Pydantic structured output, and LangChain's agent API. |
| [`agent-under-the-hood`](https://github.com/Kesigan/langchain-projects/tree/agent-under-the-hood) | Compares LangChain tool calling, Ollama function calling, and a raw ReAct-style agent loop. |

## Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)

Provider-specific requirements are listed in each branch's README.

## Using a branch

```bash
git clone https://github.com/Kesigan/langchain-projects.git
cd langchain-projects
git switch <branch-name>
uv sync
```

For example:

```bash
git switch hello-world
uv sync
uv run python main.py
```

## Documentation

Read the README on the branch you want to run. It contains the required
services, environment variables, installation commands, example commands, and
behavior of that branch's scripts.

For a cross-branch overview of the repository's components and runtime flows,
see the [Project Architecture Blueprint](./Project_Architecture_Blueprint.md).

Never commit `.env` files or API keys to the repository.
