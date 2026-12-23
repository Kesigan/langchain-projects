# LangChain Projects

Small Python examples that demonstrate how an agent loop can call tools at
three levels of abstraction:

1. LangChain's `bind_tools` API
2. Ollama's native function-calling API
3. A raw ReAct-style prompt with text parsing

The examples use a local Ollama model and a fixed in-memory shopping catalog.
No external search or database service is required.

## Examples

| File | Approach | What it demonstrates |
| --- | --- | --- |
| [`1_agent_loop_langchain_tool_calling.py`](./1_agent_loop_langchain_tool_calling.py) | LangChain tool calling | Defines tools with `@tool`, binds them to the model, and uses `ToolMessage` observations. |
| [`2_agent_loop_raw_function_calling.py`](./2_agent_loop_raw_function_calling.py) | Ollama function calling | Sends manual JSON tool schemas directly to `ollama.chat()` and dispatches returned function calls. |
| [`3_raw_react_prompt.py`](./3_raw_react_prompt.py) | Raw ReAct prompt | Places tool descriptions in the prompt and parses `Action`, `Action Input`, and `Final Answer` text with regular expressions. |

Each example asks for the price of a laptop after a gold discount. The model
must first call `get_product_price`, then call `apply_discount` with the exact
returned price.

## Requirements

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/) running locally

## Setup

From the repository root:

```bash
uv sync
ollama pull qwen3:1.7b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

The scripts use `qwen3:1.7b` by default. You can change the `MODEL` constant in
any example to use another locally installed Ollama model.

## Run

Run each implementation from the repository root:

```bash
uv run python 1_agent_loop_langchain_tool_calling.py
uv run python 2_agent_loop_raw_function_calling.py
uv run python 3_raw_react_prompt.py
```

Example output includes the selected tool, arguments, tool result, and final
answer. The loop allows at most ten iterations.

## LangSmith tracing (optional)

All three scripts use `@traceable` and can send traces to LangSmith. Tracing is
optional; set these environment variables only when you want to enable it:

```bash
export LANGCHAIN_TRACING_V2=true
export LANGCHAIN_API_KEY="your-langsmith-api-key"
export LANGCHAIN_PROJECT="langchain-projects"
```

You can also create a local `.env` file in the repository root:

```dotenv
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-api-key
LANGCHAIN_PROJECT=langchain-projects
```

Never commit `.env` files or API keys to the repository.

## How the implementations differ

- **LangChain `@tool`**: LangChain derives JSON tool schemas from type hints and
  docstrings, and exposes tool calls and observations through message objects.
- **Raw Ollama function calling**: The application defines the JSON schemas
  explicitly and converts raw function-call data into Python function calls.
- **Raw ReAct**: The application provides tool descriptions in plain text and
  relies on the model to follow a textual format. Parsing failures and
  unexpected model output are handled explicitly rather than through a native
  function-call interface.
