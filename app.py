"""
Streamlit Chat Interface
========================
A polished chat UI for the MCP-powered AI assistant. Provides
conversation history, loading indicators, and a sidebar with
app info and controls.
"""

import asyncio
import streamlit as st
from agent import process_message

# ── Page config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="✨ MCP AI Assistant",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    /* Import Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Global */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Header gradient */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.4rem;
        font-weight: 700;
        text-align: center;
        padding: 0.5rem 0 0.2rem;
    }

    .sub-header {
        text-align: center;
        color: #8b8fa3;
        font-size: 0.95rem;
        margin-bottom: 1.5rem;
        font-weight: 400;
    }

    /* Chat message cards */
    .stChatMessage {
        border-radius: 16px !important;
        margin-bottom: 0.6rem !important;
        border: 1px solid rgba(128,128,128,0.08) !important;
        box-shadow: 0 1px 4px rgba(0,0,0,0.04) !important;
    }

    /* Input box */
    .stChatInput > div {
        border-radius: 14px !important;
        border: 2px solid #667eea !important;
        transition: box-shadow 0.2s ease;
    }
    .stChatInput > div:focus-within {
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.25) !important;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1c2e 0%, #0f1117 100%);
    }
    section[data-testid="stSidebar"] .stMarkdown {
        color: #c8cad8;
    }

    /* Sidebar card */
    .sidebar-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 12px;
        padding: 1rem;
        margin-bottom: 1rem;
    }
    .sidebar-card h4 {
        color: #a3a8c3;
        margin-bottom: 0.5rem;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .sidebar-card p, .sidebar-card li {
        color: #8b8fa3;
        font-size: 0.85rem;
        line-height: 1.5;
    }

    /* Spinner colour tweak */
    .stSpinner > div > div {
        border-top-color: #667eea !important;
    }

    /* Scrollbar */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: transparent; }
    ::-webkit-scrollbar-thumb { background: #667eea44; border-radius: 3px; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🤖 MCP Assistant")
    st.markdown("---")

    st.markdown(
        """
        <div class="sidebar-card">
            <h4>About</h4>
            <p>An intelligent assistant powered by <b>Model Context Protocol (MCP)</b>,
            <b>LangGraph</b>, and <b>Groq</b>.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-card">
            <h4>🛠️ Available Tools</h4>
            <ul style="padding-left:1.2rem; margin:0;">
                <li><b>📄 Read File</b> — read any file</li>
                <li><b>✏️ Write File</b> — create / overwrite files</li>
                <li><b>📁 List Directory</b> — browse folders</li>
                <li><b>🔍 Web Search</b> — search the web via Tavily</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-card">
            <h4>💡 Try Asking</h4>
            <ul style="padding-left:1.2rem; margin:0;">
                <li>"List the files in the current directory"</li>
                <li>"Search the web for latest AI news"</li>
                <li>"Write 'Hello MCP!' to hello.txt"</li>
                <li>"Read hello.txt"</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("---")
    if st.button("🗑️  Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown(
        "<p style='text-align:center;color:#555;font-size:0.75rem;margin-top:2rem;'>"
        "Built with FastMCP · LangGraph · Groq · Streamlit</p>",
        unsafe_allow_html=True,
    )

# ── Main area ──────────────────────────────────────────────────────────────
st.markdown('<p class="main-header">✨ MCP AI Assistant</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Powered by Model Context Protocol &nbsp;•&nbsp; LangGraph &nbsp;•&nbsp; Groq</p>',
    unsafe_allow_html=True,
)

# ── Session state ──────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Render history ─────────────────────────────────────────────────────────
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# ── Chat input ─────────────────────────────────────────────────────────────
if user_input := st.chat_input("Ask me anything …"):
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    # Process & show assistant response
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("🔄 Thinking …"):
            try:
                response = asyncio.run(process_message(user_input))
            except Exception as e:
                response = f"⚠️ An error occurred:\n```\n{e}\n```"

        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})
