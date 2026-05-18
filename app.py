import json
import uuid
from datetime import datetime
from pathlib import Path

import streamlit as st
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq

from backend.btw_handler import handle_btw
from backend.vector_store import list_papers
from backend.rag_graph import build_graph
from ui.styles import inject_styles
from ui.sidebar import render_sidebar
from ui.chat import render_header, render_chat_history, render_btw_response, stream_graph_response

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(page_title="Nova", page_icon="✦", layout="centered")
inject_styles()

# ── Cached resources ───────────────────────────────────────────────────────────

@st.cache_resource
def get_graph():
    return build_graph()


@st.cache_resource
def get_naming_llm():
    return ChatGroq(model="llama-3.1-8b-instant")


graph = get_graph()
_rename_llm = get_naming_llm()
SESSIONS_FILE = Path("sessions.json")


# ── Session persistence ───────────────────────────────────────────────────────

CHATS_DIR = Path("chats")
CHATS_DIR.mkdir(exist_ok=True)


def load_sessions() -> dict:
    try:
        return json.loads(SESSIONS_FILE.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_sessions(sessions_meta: dict) -> None:
    SESSIONS_FILE.write_text(json.dumps(sessions_meta, indent=2), encoding="utf-8")


def save_chats(session_id: str, chats: list[dict]) -> None:
    """Persist chat messages to a JSON file for the session."""
    # Strip non-serializable graph_state for storage
    serializable = []
    for msg in chats:
        entry = {"role": msg["role"], "content": msg["content"]}
        if "turn" in msg:
            entry["turn"] = msg["turn"]
        serializable.append(entry)
    chat_file = CHATS_DIR / f"{session_id}.json"
    chat_file.write_text(json.dumps(serializable, indent=2), encoding="utf-8")


def load_chats(session_id: str) -> list[dict]:
    """Load chat messages from the JSON file for a session."""
    chat_file = CHATS_DIR / f"{session_id}.json"
    try:
        return json.loads(chat_file.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# ── Session management ────────────────────────────────────────────────────────

def generate_session_name(first_message: str) -> str:
    try:
        response = _rename_llm.invoke([
            {
                "role": "system",
                "content": (
                    "Generate a concise 3-5 word title for a research chat session "
                    "based on the user's first message. Return only the title, "
                    "no punctuation at the end, no quotes."
                ),
            },
            {"role": "user", "content": first_message[:500]},
        ])
        return response.content.strip()
    except Exception:
        return "New Session"


def maybe_rename_session(session_id: str, first_message: str) -> None:
    if st.session_state.sessions_meta.get(session_id, {}).get("is_named"):
        return
    name = generate_session_name(first_message)
    st.session_state.sessions_meta[session_id]["name"] = name
    st.session_state.sessions_meta[session_id]["is_named"] = True
    save_sessions(st.session_state.sessions_meta)


def create_session() -> str:
    sid = str(uuid.uuid4())
    st.session_state.sessions_meta[sid] = {
        "id": sid,
        "name": "New Session",
        "created_at": datetime.now().isoformat(),
        "is_named": False,
    }
    save_sessions(st.session_state.sessions_meta)
    st.session_state.chats[sid] = []
    st.session_state.turns[sid] = 0
    return sid


def switch_session(session_id: str) -> None:
    st.session_state.active_session_id = session_id
    # Load chat history from JSON file
    if session_id not in st.session_state.chats or not st.session_state.chats[session_id]:
        st.session_state.chats[session_id] = load_chats(session_id)
    turn_count = sum(1 for m in st.session_state.chats[session_id] if m["role"] == "assistant")
    st.session_state.turns[session_id] = turn_count


# ── Sidebar callbacks ─────────────────────────────────────────────────────────

def on_new_chat():
    new_sid = create_session()
    st.session_state.active_session_id = new_sid
    st.rerun()


def on_switch_session(sid: str):
    switch_session(sid)
    st.rerun()


def on_delete_session(sid: str):
    """Delete a session and switch to the latest remaining one."""
    st.session_state.sessions_meta.pop(sid, None)
    st.session_state.chats.pop(sid, None)
    st.session_state.turns.pop(sid, None)
    save_sessions(st.session_state.sessions_meta)
    # Remove the chat JSON file
    chat_file = CHATS_DIR / f"{sid}.json"
    chat_file.unlink(missing_ok=True)
    if st.session_state.active_session_id == sid:
        if st.session_state.sessions_meta:
            latest = max(st.session_state.sessions_meta.values(), key=lambda s: s["created_at"])
            st.session_state.active_session_id = latest["id"]
        else:
            new_sid = create_session()
            st.session_state.active_session_id = new_sid
    st.rerun()


# ── Bootstrap ─────────────────────────────────────────────────────────────────
if "sessions_meta" not in st.session_state:
    st.session_state.sessions_meta = load_sessions()
if "chats" not in st.session_state:
    st.session_state.chats = {}
if "turns" not in st.session_state:
    st.session_state.turns = {}
if "active_session_id" not in st.session_state:
    if st.session_state.sessions_meta:
        latest = max(
            st.session_state.sessions_meta.values(),
            key=lambda s: s["created_at"],
        )
        switch_session(latest["id"])
    else:
        sid = create_session()
        st.session_state.active_session_id = sid

active_sid = st.session_state.active_session_id

# ── Render UI ──────────────────────────────────────────────────────────────────

try:
    doc_count = len(list_papers(active_sid))
except Exception:
    doc_count = 0

render_sidebar(active_sid, st.session_state.sessions_meta, on_new_chat, on_switch_session, on_delete_session)
render_header(doc_count=doc_count)
render_chat_history(st.session_state.chats.get(active_sid, []))

# ── Chat input ─────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Ask about your papers, verify a claim, or search the web…"):
    is_btw = prompt.strip().lower().startswith("/btw")

    if is_btw:
        render_btw_response(prompt, handle_btw)
    else:
        if active_sid not in st.session_state.chats:
            st.session_state.chats[active_sid] = []
        if active_sid not in st.session_state.turns:
            st.session_state.turns[active_sid] = 0

        is_first_message = len(st.session_state.chats[active_sid]) == 0

        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.chats[active_sid].append({"role": "user", "content": prompt})
        st.session_state.turns[active_sid] += 1
        current_turn = st.session_state.turns[active_sid]

        if is_first_message:
            maybe_rename_session(active_sid, prompt)

        input_state = {
            "messages": [HumanMessage(content=prompt)],
            "session_id": active_sid,
            "query": prompt,
            "route": None,
            "retrieved_docs": [],
            "retrieval_attempts": 0,
            "claim_verdict": None,
            "claim_source": None,
            "superseding_papers": [],
            "answer": None,
            "is_relevant": None,
            "rewrite_count": 0,
        }
        config = {"configurable": {"thread_id": active_sid}}

        with st.chat_message("assistant"):
            response_text, state_snapshot = stream_graph_response(graph, input_state, config)
            with st.expander(f"📊 Graph state · turn {current_turn}", expanded=False):
                st.json(state_snapshot)

        st.session_state.chats[active_sid].append(
            {
                "role": "assistant",
                "content": response_text,
                "graph_state": state_snapshot,
                "turn": current_turn,
            }
        )

        # Persist chat history to JSON
        save_chats(active_sid, st.session_state.chats[active_sid])

        if is_first_message:
            st.rerun()
