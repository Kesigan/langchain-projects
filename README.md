# Hello World LangChain Examples

This branch contains two examples:

- `main.py` summarizes text about A. P. J. Abdul Kalam with a LangChain
  prompt chain and a local Ollama model.
- `qroq-models.py` requests the model list from Groq's OpenAI-compatible API.

## Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) running locally
- A Groq API key only for `qroq-models.py`

## Setup

```bash
uv sync
ollama pull gemma3:270m
```

Copy the environment template and add your Groq key when needed:

```bash
cp .env.example .env
```

The hello-world summary example uses only Ollama and does not require a Groq
key. `qroq-models.py` requires `GROQ_API_KEY`.

## Run

Run the local Ollama summary chain:

```bash
uv run python main.py
```

List models available through Groq:

```bash
export GROQ_API_KEY="your-groq-api-key"
uv run python qroq-models.py
```

You can instead place `GROQ_API_KEY` in `.env`; `python-dotenv` loads it
before the script makes the API request.

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `GROQ_API_KEY` | For `qroq-models.py` | Authenticates the Groq REST API request. |
| `OPENAI_API_KEY` | No by default | Reserved for the optional OpenAI model configuration in `main.py`. |
| `LANGSMITH_*` | No | Optional LangSmith tracing configuration. |

Never commit `.env` or credentials to the repository.