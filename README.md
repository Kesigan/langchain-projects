# LangChain Projects

A collection of focused Python examples for learning LangChain and agent
tool-calling patterns. This branch currently contains three implementations of
the same local shopping-agent workflow.

## Examples on this branch

| File | Approach | What it demonstrates |
| --- | --- | --- |
| [`1_agent_loop_langchain_tool_calling.py`](./1_agent_loop_langchain_tool_calling.py) | LangChain tool calling | Defines tools with `@tool`, binds them with `bind_tools`, and passes observations as `ToolMessage` objects. |
| [`2_agent_loop_raw_function_calling.py`](./2_agent_loop_raw_function_calling.py) | Ollama function calling | Defines JSON tool schemas manually and dispatches model-requested Python functions. |
| [`3_raw_react_prompt.py`](./3_raw_react_prompt.py) | Raw ReAct prompt | Describes tools in text and parses `Action`, `Action Input`, and `Final Answer` with regular expressions. |

The scripts use a fixed in-memory product catalog. They ask for a laptop's
price after a gold discount, requiring a price lookup before applying the
discount. They are standalone demonstrations, not a production agent service
or a RAG implementation.

## Other repository examples

| Branch | Description |
| --- | --- |
| [`main`](https://github.com/Kesigan/langchain-projects/tree/main) | Repository overview and branch index. |
| [`hello-world`](https://github.com/Kesigan/langchain-projects/tree/hello-world) | Local Ollama text-summary chain and a Groq model-list example. |
| [`search-agent`](https://github.com/Kesigan/langchain-projects/tree/search-agent) | OpenAI and Tavily search agent with Pydantic structured output. |
| [`agent-under-the-hood`](https://github.com/Kesigan/langchain-projects/tree/agent-under-the-hood) | Agent-loop implementations and supporting documentation. |

## Requirements and setup

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) running locally

Install dependencies and download the default model:

```bash
uv sync
ollama pull qwen3:1.7b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

## Run

From the repository root, run any one of the examples:

```bash
uv run python 1_agent_loop_langchain_tool_calling.py
uv run python 2_agent_loop_raw_function_calling.py
uv run python 3_raw_react_prompt.py
```

Each loop has a ten-iteration limit. The `MODEL` constant in a script can be
changed to use another locally installed Ollama model.

## Optional LangSmith tracing

The examples use LangSmith tracing decorators. To send traces, configure these
environment variables or put them in a local `.env` file:

```dotenv
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=langchain-projects
```

Tracing is optional. Never commit `.env` files or API keys.