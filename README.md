# Travel Agent Trail 🌍✈️

A smart AI Travel Assistant that helps you plan your trips by checking real-time weather and recommending suitable attractions.

## 🎯 Project Objective

The goal of this project is to demonstrate a basic **AI Agent** implementation using the **ReAct (Reasoning + Acting)** pattern. The agent understands user requests, decides which tools to use (Weather API or Search API), executes them, and synthesizes the information to provide a helpful response.

## 🏗 Architecture

The system consists of a central Agent loop that interacts with an LLM and external tools.

![Architecture Diagram](https://mermaid.ink/img/CmdyYXBoIFRECiAgICBVc2VyW1VzZXIgUmVxdWVzdF0gLS0-IEFnZW50CiAgICBBZ2VudFtUcmF2ZWwgQWdlbnQgTExNXSAtLSBUaG91Z2h0IC0tPiBEZWNpc2lvbntOZWVkIFRvb2xzP30KICAgIERlY2lzaW9uIC0tIFllcyAtLT4gVG9vbHMKICAgIERlY2lzaW9uIC0tIE5vIC0tPiBGaW5hbFtGaW5hbCBBbnN3ZXJdCiAgICAKICAgIHN1YmdyYXBoIFRvb2xzCiAgICAgICAgV2VhdGhlcltXZWF0aGVyIFRvb2xdIC0tPiB8d3R0ci5pbnwgUmVhbFRpbWVEYXRhCiAgICAgICAgU2VhcmNoW1NlYXJjaCBUb29sXSAtLT4gfFRhdmlseXwgUmVjb21tZW5kYXRpb25zCiAgICBlbmQKICAgIAogICAgVG9vbHMgLS0-IEFnZW50CiAgICBGaW5hbCAtLT4gVXNlcgo=)

## ✨ Features

- **Intelligent Reasoning**: Uses an LLM to parse natural language and plan actions.
- **Real-time Weather**: Checks current weather conditions for any city using `wttr.in`.
- **Smart Recommendations**: Searches for the best attractions based on the specific city and current weather using `Tavily Search`.
- **Conversation Loop**: Maintains a thought-action loop to solve complex multi-step queries.

## 🚀 Getting Started

### Prerequisites

You need the following API keys in a `.env` file:
- `GPTs_API_KEY`: Your LLM API Key.
- `GPTs_BASE_URL`: Base URL for the LLM API.
- `MODEL_ID`: Model name (e.g., `gpt-4o`).
- `TAVILY_API_KEY`: API key for Tavily Search.

### Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   # Using pip
   pip install openai python-dotenv requests tavily-python
   
   # Or using uv (if pyproject.toml is present)
   uv sync
   ```

### Usage

Run the agent script:

```bash
python src/agent.py
```

The agent will initialize, check the weather for a predefined query (default is checking weather in Kunming and recommending attractions), and provide travel recommendations.

## 📂 Project Structure

- [`src/agent.py`](src/agent.py): Main agent logic and execution loop.
- [`src/tools/weather_tool.py`](src/tools/weather_tool.py): Tool for fetching weather data.
- [`src/tools/search_tool.py`](src/tools/search_tool.py): Tool for searching attractions.
