# Calculator MCP Server

A simple Model Context Protocol (MCP) calculator server built with [`FastMCP`](https://github.com/modelcontextprotocol/python-sdk), along with an interactive AI client powered by OpenRouter tool calling.

## Features

- **MCP Calculator Server** (`main.py`): Exposes arithmetic tools over `stdio` transport using `FastMCP`.
- **AI MCP Client** (`client.py`): Connects to the local MCP server, discovers available tools, and lets an OpenRouter model invoke them to answer math questions.
- **OpenRouter API Check** (`test_api.py`): Quick script to verify your OpenRouter API key and model configuration.

## Available MCP Tools

| Tool | Parameters | Description |
| :--- | :--- | :--- |
| `add` | `a: float, b: float` | Add two numbers |
| `subtract` | `a: float, b: float` | Subtract `b` from `a` |
| `multiply` | `a: float, b: float` | Multiply two numbers |
| `divide` | `a: float, b: float` | Divide `a` by `b` (raises an error if `b == 0`) |
| `power` | `a: float, b: float` | Calculate `a` raised to the power of `b` |

## Project Structure

```text
calculator-mcp-server/
├── main.py            # FastMCP calculator server
├── client.py          # MCP stdio client + OpenRouter tool-calling loop
├── test_api.py        # OpenRouter connectivity test script
├── pyproject.toml     # Project metadata and dependencies
├── uv.lock            # Locked dependency versions
├── .python-version    # Python 3.12
└── .gitignore
```

## Prerequisites

- Python `>= 3.12`
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`
- An [OpenRouter](https://openrouter.ai/) API key (for `client.py` and `test_api.py`)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/TanviMayani/calculator-mcp-server.git
   cd calculator-mcp-server
   ```

2. **Install dependencies**

   Using `uv`:

   ```bash
   uv sync
   ```

   Or using `pip`:

   ```bash
   pip install "mcp[cli]>=1,<2" openai python-dotenv
   ```

3. **Configure environment variables**

   Create a `.env` file in the project root:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   OPENROUTER_MODEL=openrouter/free
   ```

   > `OPENROUTER_MODEL` is optional and defaults to `openrouter/free`.

## Usage

### 1. Test the OpenRouter API connection

```bash
uv run python test_api.py
```

### 2. Run the Calculator AI Client

This automatically starts `main.py` via MCP `stdio`, discovers the calculator tools, and prompts you for a question:

```bash
uv run python client.py
```

Example prompt:
```text
Ask your calculator AI: What is (12 + 8) * 5, and raise the result to the power of 2?
```

### 3. Run the MCP Server directly

```bash
uv run python main.py
```
