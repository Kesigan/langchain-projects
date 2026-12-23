# Search Agent Example

This branch demonstrates a LangChain agent that uses Tavily web search and
returns a validated Pydantic response with an answer and source URLs.

## Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key
- A Tavily API key

## Setup

```bash
uv sync
cp .env.example .env
```

Add the required credentials to `.env`:

```dotenv
OPENAI_API_KEY=your-openai-api-key
TAVILY_API_KEY=your-tavily-api-key
```

## Run

```bash
uv run python main.py
```

The script creates a `ChatOpenAI` agent using `gpt-4o`, gives it
`TavilySearch`, and asks for three LinkedIn AI-engineer job postings in the
Chennai area. It requests an `AgentResponse` containing an answer and source
URLs.

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `OPENAI_API_KEY` | Yes | Authenticates requests to OpenAI. |
| `TAVILY_API_KEY` | Yes | Authenticates Tavily search requests. |
| `LANGSMITH_*` | No | Optional LangSmith tracing configuration. |

Never commit `.env` or credentials to the repository.