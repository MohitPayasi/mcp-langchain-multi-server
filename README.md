# MCP LangChain Multi-Server Agent

A multi-server **Model Context Protocol (MCP)** example built with **FastMCP**, **LangChain MCP Adapters**, **LangGraph**, and **Groq**, demonstrating how a single agent can connect to both local `stdio` and remote `streamable-http` MCP servers.

## Project Structure

- `mathserver.py` — Local MCP server (`stdio` transport) exposing `add`, `subtract`, `multiply`, and `divide` tools.
- `weather.py` — HTTP MCP server (`streamable-http` transport on `http://localhost:8000/mcp`) exposing the `get_weather` tool via the OpenWeatherMap API.
- `client.py` — `MultiServerMCPClient` that loads tools from both servers, binds them to `ChatGroq` (`openai/gpt-oss-120b`), and runs a LangGraph ReAct agent (`create_react_agent`) with LangSmith tracing enabled.
- `pyproject.toml` & `uv.lock` — Python `>=3.13` dependencies managed with [`uv`](https://docs.astral.sh/uv/).

## Prerequisites

- Python `>=3.13`
- [`uv`](https://docs.astral.sh/uv/) installed
- A [Groq API key](https://console.groq.com/)
- *(Optional)* A [LangSmith API key](https://smith.langchain.com/) for tracing
- *(Optional)* An [OpenWeatherMap API key](https://openweathermap.org/api) for live weather lookups in `weather.py`

## Setup

1. **Install dependencies:**
   ```powershell
   uv sync
   ```

2. **Create a `.env` file** in the project root:
   ```env
   GROQ_API_KEY=your_groq_api_key
   LANGSMITH_API_KEY=your_langsmith_api_key
   ```

3. **Configure the weather API key:**
   In `weather.py`, replace `YOUR_API_KEY` with your OpenWeatherMap API key.

## Running the Project

Because `weather.py` uses the `streamable-http` transport, start it first in a separate terminal (`mathserver.py` is launched automatically by `client.py` over `stdio`).

**Terminal 1 — Start the Weather MCP server:**
```powershell
uv run weather.py
```

**Terminal 2 — Run the MCP client:**
```powershell
uv run client.py
```
