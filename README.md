# 🤖 Intelligent AI Assistant with Model Context Protocol (MCP)

An intelligent, protocol-standardized AI assistant that demonstrates the power of **Anthropic's Model Context Protocol (MCP)** for seamless tool integration. The system leverages **FastMCP** for custom tool development, **LangGraph** for reasoning and workflow orchestration, and multiple MCP servers for diverse functionality — all powered by **Groq's** ultra-fast LLM inference.

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1.0-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM-F55036?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Chat_UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-Protocol-764BA2?style=for-the-badge)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [How It Works](#how-it-works)
- [Available Tools](#available-tools)
- [Example Queries](#example-queries)

---

## Overview

In today's complex software development landscape, developers struggle with fragmented tooling ecosystems, spending significant time integrating disparate APIs and managing inconsistent interfaces. This project solves that problem by leveraging **Anthropic's Model Context Protocol (MCP)** — a universal protocol for AI-tool communication.

The system operates through FastMCP servers that expose tools via standardized endpoints, allowing a LangGraph ReAct agent to dynamically discover and utilize available functionality. By implementing both a **custom FastMCP server** (file operations) and integrating **prebuilt MCP servers** (Tavily web search), the system demonstrates the full potential of the MCP ecosystem.

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                        User                             │
│                         │                               │
│                    Chat Message                         │
│                         ▼                               │
│              ┌─────────────────────┐                    │
│              │  Streamlit Web App  │                    │
│              │     (app.py)        │                    │
│              └────────┬────────────┘                    │
│                       │                                 │
│                       ▼                                 │
│            ┌──────────────────────┐                     │
│            │  LangGraph ReAct     │                     │
│            │  Agent (agent.py)    │                     │
│            │  + Groq LLM          │                     │
│            └───┬─────────────┬────┘                     │
│                │             │                          │
│         Tool List      Tool List                        │
│                │             │                          │
│                ▼             ▼                           │
│   ┌──────────────────┐  ┌──────────────────┐           │
│   │  FastMCP Custom   │  │  Tavily MCP      │           │
│   │  Server           │  │  Server          │           │
│   │  (filesystem)     │  │  (web search)    │           │
│   └──────────────────┘  └──────────────────┘           │
└─────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.12+ |
| **LLM Provider** | Groq (llama-3.1-8b-instant) |
| **Agent Framework** | LangGraph (ReAct Agent) |
| **Tool Protocol** | Model Context Protocol (MCP) |
| **Custom Server** | FastMCP 3.x |
| **Web Search** | Tavily MCP Server |
| **Chat Interface** | Streamlit |
| **LLM Integration** | LangChain + langchain-groq |
| **MCP Adapters** | langchain-mcp-adapters |

---

## Features

- 🔄 **MCP Protocol Integration** — Standardized tool communication via Anthropic's MCP
- 🧠 **ReAct Agent** — Intelligent reasoning and tool selection with LangGraph
- ⚡ **Groq-Powered** — Ultra-fast LLM inference with llama-3.1-8b-instant
- 📁 **File System Operations** — Read, write, and list files through MCP tools
- 🔍 **Web Search** — Real-time web search via Tavily MCP server
- 💬 **Interactive Chat UI** — Polished Streamlit interface with conversation history
- 🔌 **Multi-Server Support** — Connects to multiple MCP servers simultaneously
- 🛠️ **Extensible** — Easy to add new FastMCP tools or prebuilt MCP servers

---

## Project Structure

```
Intelligent AI Assistant/
├── app.py                          # Streamlit chat interface
├── agent.py                        # LangGraph ReAct agent + MCP client
├── mcp_servers/
│   ├── __init__.py
│   └── filesystem_server.py        # FastMCP server with file tools
├── requirements.txt                # Python dependencies
├── .env                            # API keys (not committed)
├── .gitignore                      # Git ignore rules
└── README.md                       # This file
```

---

## Prerequisites

- **Python 3.12+** installed
- **Node.js v18+** installed (required for Tavily MCP server via `npx`)
- **Groq API Key** — Get one at [console.groq.com](https://console.groq.com)
- **Tavily API Key** — Get one at [tavily.com](https://tavily.com)
- Basic knowledge of LLMs, Python, and Agentic AI concepts

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sandeep45-cyber/Langraph-FastMCP.git
cd Langraph-FastMCP
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
# venv\Scripts\activate         # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your-groq-api-key-here
TAVILY_API_KEY=your-tavily-api-key-here
```

> ⚠️ **Note:** Utilizing Groq and Tavily APIs may result in charges. Review their pricing documentation.

---

## Usage

### Run the Streamlit Chat App

```bash
streamlit run app.py
```

The app will open at **http://localhost:8501**.

### Run the Agent via CLI (optional)

```bash
python agent.py "List the files in the current directory"
python agent.py "Search the web for latest AI news"
```

---

## How It Works

### 1. Model Context Protocol (MCP)
MCP is an open standard by Anthropic that provides a universal protocol for AI-tool communication. Instead of writing custom API integrations, tools expose themselves through standardized MCP servers.

### 2. FastMCP Custom Server
The `filesystem_server.py` implements a custom MCP server using FastMCP with stdio transport. It exposes three tools using `@mcp.tool()` decorators that the agent can discover and use dynamically.

### 3. Tavily MCP Server
A prebuilt MCP server providing web search capabilities. Runs via `npx tavily-mcp` and integrates seamlessly through the same MCP protocol.

### 4. LangGraph ReAct Agent
The agent uses the **ReAct (Reason + Act)** pattern:
1. **Reason** — Analyze the user's query and determine which tools to use
2. **Act** — Execute the selected tools via MCP
3. **Observe** — Process the tool results
4. **Respond** — Formulate a final answer

### 5. Multi-Server MCP Client
`langchain-mcp-adapters` provides `MultiServerMCPClient` which connects to multiple MCP servers, discovers all available tools, and makes them available to the LangGraph agent.

---

## Available Tools

| Tool | Source | Description |
|------|--------|-------------|
| `read_file` | FastMCP (Custom) | Read contents of any file |
| `write_file` | FastMCP (Custom) | Create or overwrite a file |
| `list_directory` | FastMCP (Custom) | List files and subdirectories |
| `tavily-search` | Tavily MCP | Search the web in real-time |

---

## Example Queries

Try these in the chat interface:

| Query | Tool Used |
|-------|-----------|
| "List the files in the current directory" | `list_directory` |
| "Read the file requirements.txt" | `read_file` |
| "Write 'Hello MCP!' to hello.txt" | `write_file` |
| "Search the web for latest news about AI agents" | `tavily-search` |
| "What files are in this project and what do they do?" | `list_directory` + `read_file` |

---

## Key Libraries

| Library | Purpose |
|---------|---------|
| `mcp` | Core MCP protocol implementation |
| `fastmcp` | Build custom MCP servers easily |
| `langchain-mcp-adapters` | Bridge MCP tools to LangChain/LangGraph |
| `langchain-groq` | Groq LLM integration for LangChain |
| `langgraph` | Agent framework with ReAct pattern |
| `streamlit` | Interactive web chat interface |
| `python-dotenv` | Environment variable management |

---

## License

This project is for educational purposes. See individual library licenses for their terms.

---

<p align="center">
  Built with ❤️ using FastMCP · LangGraph · Groq · Streamlit
</p>
