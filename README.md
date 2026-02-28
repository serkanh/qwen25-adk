# Qwen2.5 ADK Agent (Apple Silicon)

A [Google ADK](https://google.github.io/adk-docs/) agent running **Qwen2.5-14B-Instruct** locally on Apple Silicon Macs using [MLX](https://github.com/ml-explore/mlx).

## Prerequisites

- Apple Silicon Mac (M1/M2/M3/M4)
- [uv](https://docs.astral.sh/uv/) (`brew install uv`)
- ~10 GB free RAM for the 8-bit quantized model

## Setup

```bash
# Clone the repo
git clone <repo-url> && cd qwen25-adk

# Install dependencies (creates .venv automatically)
uv sync

# Install MLX model server (Apple Silicon only)
uv sync --extra mlx
```

## Running

### 1. Start the model server

```bash
uv run mlx_lm.server --model mlx-community/Qwen2.5-14B-Instruct-8bit --port 8080
```

The first run downloads the model (~5 GB). Subsequent runs load from cache.

### 2. Start the ADK web UI

In a separate terminal:

```bash
uv run adk web .
```

Open [http://localhost:8000](http://localhost:8000) and select `qwen_agent`.

## Project Structure

```
qwen25-adk/
├── pyproject.toml          # Project metadata and dependencies
├── uv.lock                 # Pinned dependency lockfile
├── qwen_agent/
│   ├── __init__.py         # Package init
│   ├── agent.py            # Agent definition + tools
│   └── .env                # ADK env config
└── README.md
```

## Tools

| Tool | Description |
|------|-------------|
| `fetch_url` | Fetches a URL and returns the HTTP status code and body text |

## Using a Different Model

Edit `qwen_agent/agent.py` and change the model name to any model available on [mlx-community](https://huggingface.co/mlx-community):

```python
model=LiteLlm(
    model="openai/<mlx-community-model-id>",
    api_base="http://localhost:8080/v1",
    api_key="no-key",
),
```

Then restart `mlx_lm.server` with the new `--model` flag.
