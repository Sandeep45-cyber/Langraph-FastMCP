"""
LangGraph ReAct Agent
=====================
Connects to two MCP servers (custom file-system + Tavily search),
loads their tools, and creates a LangGraph ReAct agent powered by
Groq (ChatGroq).
"""

import os
import sys
import asyncio
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent  # type: ignore[deprecation]

# ---------------------------------------------------------------------------
# Load environment variables
# ---------------------------------------------------------------------------
load_dotenv()

# ---------------------------------------------------------------------------
# Resolve paths
# ---------------------------------------------------------------------------
_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_FILESYSTEM_SERVER = os.path.join(_THIS_DIR, "mcp_servers", "filesystem_server.py")

# Use the same Python interpreter that is running *this* script so the
# subprocess also uses the virtual-env's packages.
_PYTHON = sys.executable


# ---------------------------------------------------------------------------
# MCP server configurations
# ---------------------------------------------------------------------------
def _server_configs() -> dict:
    """Return the MultiServerMCPClient server configuration dict."""
    return {
        "filesystem": {
            "command": _PYTHON,
            "args": [_FILESYSTEM_SERVER],
            "transport": "stdio",
        },
        "tavily": {
            "command": "npx",
            "args": ["-y", "tavily-mcp@latest"],
            "transport": "stdio",
            "env": {
                "TAVILY_API_KEY": os.getenv("TAVILY_API_KEY", ""),
            },
        },
    }


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
async def process_message(user_input: str) -> str:
    """Send *user_input* through the ReAct agent and return the response.

    This spins up the MCP client connections, discovers tools, builds the
    agent, invokes it, then tears down cleanly.
    """

    # --- LLM ---------------------------------------------------------------
    model = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY"),
    )

    # --- MCP Client → tools → agent → invoke ------------------------------
    mcp_client = MultiServerMCPClient(_server_configs())
    tools = await mcp_client.get_tools()

    agent = create_react_agent(
        model=model,
        tools=tools,
    )

    response = await agent.ainvoke(
        {"messages": [{"role": "user", "content": user_input}]}
    )

    # The last message in the response is the agent's final answer.
    ai_message = response["messages"][-1]
    return ai_message.content


# ---------------------------------------------------------------------------
# Quick CLI test
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "List the files in the current directory"
    print(f"\n🔍 Query: {query}\n")
    result = asyncio.run(process_message(query))
    print(f"🤖 Response:\n{result}")
