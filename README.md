# LangChain Projects

Small Python examples exploring LangChain models, chains, and tool-using agents.

## Projects

| Branch | Example | Description |
| --- | --- | --- |
| [`main`](https://github.com/Kesigan/langchain-projects/tree/main) | [`main.py`](https://github.com/Kesigan/langchain-projects/blob/main/main.py) | Summarizes an A. P. J. Abdul Kalam biography with the local Ollama model `gemma3:270m`. |
| [`hello-world`](https://github.com/Kesigan/langchain-projects/tree/hello-world) | [`main.py`](https://github.com/Kesigan/langchain-projects/blob/hello-world/main.py), [`qroq-models.py`](https://github.com/Kesigan/langchain-projects/blob/hello-world/qroq-models.py) | Includes the Ollama summary example and a script that lists models available through Groq. |
| [`search-agent`](https://github.com/Kesigan/langchain-projects/tree/search-agent) | [`main.py`](https://github.com/Kesigan/langchain-projects/blob/search-agent/main.py) | Uses an OpenAI chat model with Tavily Search in a LangChain agent. |

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)

Clone the repository, switch to the branch you want to run, and install its dependencies:

```bash
git clone https://github.com/Kesigan/langchain-projects.git
cd langchain-projects
git switch search-agent  # or main or hello-world
uv sync
```

## Run an example

For `main` and `hello-world`, install and start Ollama, then download the model used by the example:

```bash
ollama pull gemma3:270m
uv run python main.py
```

For `search-agent`, set your OpenAI and Tavily API keys in the environment (or in a local `.env` file):

```bash
export OPENAI_API_KEY="your-openai-api-key"
export TAVILY_API_KEY="your-tavily-api-key"
uv run python main.py
```

On the `hello-world` branch, the Groq model-list example requires `GROQ_API_KEY`:

```bash
export GROQ_API_KEY="your-groq-api-key"
uv run python qroq-models.py
```

Never commit API keys or other secrets to the repository.
