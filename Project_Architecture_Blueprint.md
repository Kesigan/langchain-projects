# Project Architecture Blueprint

**Generated:** 2026-12-23  
**Scope:** Repository branches `main`, `hello-world`, `search-agent`, and
`agent-under-the-hood`  
**Primary focus:** `agent-under-the-hood`

## 1. Purpose and architecture summary

This repository is a set of small, independent Python learning examples. It is
not a single deployable service: each branch demonstrates a different LangChain
or model-integration pattern. The examples are script-oriented and use direct
function calls rather than a shared application, API, or persistence layer.

On `agent-under-the-hood`, three scripts solve the same fixed shopping-assistant
task using progressively lower-level orchestration:

1. LangChain tool binding and message objects.
2. Ollama's native function-calling interface with manually declared schemas.
3. A plain ReAct prompt with regular-expression parsing.

The shared catalog and discount logic are in-memory functions defined inside
each script. They are repeated intentionally so the orchestration approaches
can be compared independently.

## 2. Repository and branch map

| Branch | Architecture and responsibility |
| --- | --- |
| `main` | Documentation and branch index; no application code at the branch tip. |
| `hello-world` | One LangChain prompt chain using local Ollama for a fixed text-summary example; a separate script calls Groq's model-list REST endpoint. |
| `search-agent` | A LangChain agent using OpenAI and Tavily Search, with a Pydantic response schema for the answer and source URLs. |
| `agent-under-the-hood` | Three standalone agent-loop examples comparing LangChain tools, native Ollama function calls, and ReAct text parsing. Also contains a minimal `main.py` scaffold. |

These are branch-level alternatives, not modules wired together at runtime.
Each branch has its own dependency manifest and lockfile; switch to a branch
before following its README setup instructions.

## 3. System context and runtime flow

The following flow describes the three `agent-under-the-hood` scripts. A user
starts one script from the command line; the script owns the loop, tool
execution, and output. Ollama is called locally over its client interface.
LangSmith tracing is optional.

```mermaid
flowchart LR
    U[User / terminal] --> S[Selected Python example]
    S -->|prompt or messages| M[Local Ollama model]
    M -->|tool call or ReAct text| S
    S -->|invoke function| T[In-memory catalog and discount tools]
    T -->|observation| S
    S -->|next turn, if needed| M
    S -->|print final answer| U
    S -. optional tracing .-> LS[LangSmith]
```

Each iteration either returns a final answer or processes a tool request and
feeds its result into the next turn. The loop is capped at ten iterations.

### Agent implementation variants

| Script | Model interface | Tool representation | Orchestration |
| --- | --- | --- | --- |
| `1_agent_loop_langchain_tool_calling.py` | LangChain chat-model wrapper for Ollama | `@tool` functions bound with `bind_tools` | Reads structured tool calls, invokes a LangChain tool, and appends a `ToolMessage`. |
| `2_agent_loop_raw_function_calling.py` | `ollama.chat()` | Explicit JSON function schemas | Reads Ollama's function-call response and invokes the matching Python function directly. |
| `3_raw_react_prompt.py` | `ollama.chat()` without native tool schemas | Tool signatures and descriptions embedded in a prompt | Parses `Action`, `Action Input`, and `Final Answer` text and adds observations to a scratchpad. |

## 4. Components, boundaries, and dependencies

- **Entry points:** Each example is an executable Python file with a `__main__`
  block and a hard-coded demonstration question. `main.py` is a separate
  placeholder and is not the entry point for the three comparisons.
- **Tool layer:** The example functions look up a product price and apply a
  discount. There is no external catalog, database, repository abstraction, or
  transaction boundary.
- **Orchestration layer:** Each script manages prompts or messages, model
  requests, tool dispatch, observations, iteration limits, and terminal output.
- **Model boundary:** Ollama runs the configured `qwen3:1.7b` model locally by
  default. The `MODEL` constant can be changed in each script.
- **Tracing boundary:** `@traceable` instruments functions for optional
  LangSmith tracing. `.env.example` is a template; users provide their own
  credentials locally.
- **Dependency management:** Python 3.12+ and `uv` are used. Dependencies are
  declared in `pyproject.toml` and pinned by `uv.lock`.

The agent examples are single-process and synchronous. There are no HTTP
endpoints, background workers, queues, shared services, or persistent state in
this branch.

## 5. Data and interaction model

The shopping examples use literal dictionaries as a small in-memory catalog.
Product names map to prices; discount tiers map to percentages. Inputs and
results are carried through model messages or the ReAct scratchpad. Nothing is
persisted between runs.

```mermaid
sequenceDiagram
    actor User
    participant Script as Agent script
    participant Model as Ollama model
    participant Tool as Local Python tool
    User->>Script: Ask for product price after discount
    Script->>Model: Prompt/messages and available tools
    Model-->>Script: Tool request or formatted ReAct action
    Script->>Tool: Invoke price or discount function
    Tool-->>Script: Observation
    Script->>Model: Append observation and continue
    Model-->>Script: Final answer (or another tool request)
    Script-->>User: Print result
```

## 6. Cross-cutting concerns and current constraints

- **Configuration and secrets:** The model name and iteration cap are constants.
  `python-dotenv` loads local environment values. Keep real API keys out of
  source control; tracing is optional.
- **Observability:** The scripts print prompts' progress, selected tools, and
  results. LangSmith tracing can add remote traces when enabled. Do not enable
  tracing for sensitive inputs unless that data flow is acceptable.
- **Errors and limits:** The loops stop after ten iterations. The LangChain and
  raw function-calling examples raise an error for an unknown tool; the ReAct
  example reports parsing/tool errors in its loop. A failed parse or exhausted
  loop can result in `None`, rather than a structured error response.
- **Tool-call count:** The first two examples intentionally process only the
  first tool call returned in an iteration. Additional simultaneous tool calls
  are not dispatched in that same iteration.
- **Input validation:** The examples are demonstrations, not hardened business
  logic. Product lookup returns `0` for an unknown product; discount handling
  defaults to no discount for an unknown tier. The ReAct parser expects
  comma-separated scalar arguments and is format-sensitive.
- **Security boundary:** There is no user authentication or authorization
  layer. Tools are local functions with fixed behavior and no external side
  effects, but the model output still controls which known tool is requested.

## 7. Testing, deployment, and operations

The repository does not currently define a test suite or CI workflow. Syntax
compilation can catch basic Python errors, but it does not verify model
connectivity, tool-call behavior, or output correctness. Running the examples
requires an Ollama installation, the configured model, and a working local
Ollama service. LangSmith is optional.

There is no deployment topology: the agent examples run locally as command-line
programs. No container, cloud runtime, database, or production monitoring
configuration is present. The `search-agent` and `hello-world` branches have
their own provider/service dependencies documented in their branch READMEs.

## 8. Extension guidance

To preserve the educational comparison:

1. Add a new standalone script when demonstrating a distinct orchestration
   approach; describe its differences in `README.md`.
2. Keep the question, catalog, and discount behavior equivalent across
   comparison scripts so the orchestration technique remains the main variable.
3. If adding a tool, update its implementation and the relevant tool schema or
   prompt description together. Add focused tests for its behavior and for
   malformed or unknown inputs.
4. If extracting shared code, preserve the ability to understand and run each
   approach independently, and call out the change in the documentation.
5. Add external providers or services through explicit dependencies and
   documented environment variables. Never check in populated secrets.
6. If turning an example into an application, introduce request validation,
   structured error handling, tests, and an explicit security/observability
   policy before exposing tools beyond the local demonstration.

## 9. Decisions and governance

No formal architecture decision records or automated architecture-compliance
checks were found. The following are observations from the current code, not
claims about documented historical intent:

- The examples are separate files to make alternative agent-loop mechanisms
  visible side by side.
- The raw function-calling example spells out schemas that the LangChain
  `@tool` example derives from function metadata.
- The raw ReAct example removes native tool-call support to demonstrate the
  prompt-and-parse approach and its format sensitivity.
- The catalog is deliberately local and small; it is not an integration with
  live inventory or pricing data.

Keep this blueprint and the branch READMEs aligned whenever files, dependencies,
provider requirements, or execution flows change.
