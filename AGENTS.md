## Cursor Cloud specific instructions

This is a Python 3.13 project using **uv** as the package manager. Dependencies are declared in `pyproject.toml` with a lockfile at `uv.lock`.

### Running code

- `uv run main.py` — hello-world entry point
- `uv run agentsimple/basic_llm.py` — basic LLM demo (requires `OPENAI_API_KEY`)
- `uv run agentsimple/simple_agent.py` — agent with tools (requires `OPENAI_API_KEY`)
- `uv run agentsimple/agent_with_memory.py` — agent with memory (requires `OPENAI_API_KEY`)
- The `agentsearch/` module also requires `TAVILY_API_KEY`

### Linting

No linter is configured in the project. Use `ruff check .` (installed as a uv tool) for basic lint checks. The codebase has pre-existing unused-import warnings.

### Testing

No test suite exists in this project.

### Environment variables

Both `OPENAI_API_KEY` and `TAVILY_API_KEY` are loaded from a `.env` file via `python-dotenv`. Create a `.env` file in the project root with these keys to run the LLM-dependent scripts.

### Gotchas

- `uv` must be on PATH (`$HOME/.local/bin`). The update script installs it if missing.
- Python 3.13 is required (`.python-version`). `uv sync` auto-downloads it if not present.
