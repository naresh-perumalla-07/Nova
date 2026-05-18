"""Sidebar component for Nova — sessions, uploads, and source management."""

import tempfile
from pathlib import Path

import streamlit as st

from backend.paper_loader import load_arxiv, load_document, load_webpage
from backend.vector_store import add_paper, list_papers


def render_sidebar(active_sid: str, sessions_meta: dict, on_new_chat, on_switch_session, on_delete_session):
    """Render the full sidebar: brand, sessions, document uploaders, loaded docs."""
    with st.sidebar:
        # ── Brand ──────────────────────────────────────────────────────
        st.markdown('<p class="sidebar-brand-kicker">RESEARCH ASSISTANT</p>', unsafe_allow_html=True)
        st.markdown('<p class="sidebar-brand-title">Nova</p>', unsafe_allow_html=True)
        st.markdown(
            '<p class="sidebar-brand-desc">Paper chat, claim checks, and session-based source memory.</p>',
            unsafe_allow_html=True,
        )

        # ── New Chat ───────────────────────────────────────────────────
        if st.button("＋ New Chat", use_container_width=True, key="btn_new_chat"):
            on_new_chat()

        st.divider()

        # ── Sessions ───────────────────────────────────────────────────
        st.markdown('<p class="sidebar-section-label">CHATS</p>', unsafe_allow_html=True)

        sorted_sessions = sorted(
            sessions_meta.values(),
            key=lambda s: s["created_at"],
            reverse=True,
        )
        for session in sorted_sessions:
            sid = session["id"]
            is_active = sid == active_sid
            btn_type = "primary" if is_active else "secondary"

            col_name, col_del = st.columns([5, 1])
            with col_name:
                if st.button(
                    session["name"],
                    key=f"sess_{sid}",
                    use_container_width=True,
                    type=btn_type,
                ):
                    if not is_active:
                        on_switch_session(sid)
            with col_del:
                if st.button("×", key=f"del_{sid}"):
                    on_delete_session(sid)

        st.divider()

        # ── Add Sources ────────────────────────────────────────────────
        st.markdown('<p class="sidebar-section-label">ADD SOURCES</p>', unsafe_allow_html=True)

        # Upload files
        with st.expander("Upload Files", expanded=False):
            uploaded_files = st.file_uploader(
                "PDF, TXT, or Markdown",
                type=["pdf", "txt", "md", "markdown"],
                accept_multiple_files=True,
                key=f"uploader_{active_sid}",
                label_visibility="collapsed",
            )
            if st.button("Add Files", use_container_width=True, key="btn_add_files"):
                if uploaded_files:
                    _process_uploaded_files(uploaded_files, active_sid)
                else:
                    st.warning("No files selected.")

        # Web URLs
        with st.expander("Web Pages", expanded=False):
            url_input = st.text_area(
                "URLs (one per line)",
                key=f"url_area_{active_sid}",
                height=80,
                label_visibility="collapsed",
                placeholder="https://example.com/paper",
            )
            if st.button("Load URLs", use_container_width=True, key="btn_load_urls"):
                urls = [u.strip() for u in url_input.splitlines() if u.strip()]
                if urls:
                    _process_urls(urls, active_sid)
                else:
                    st.warning("Enter at least one URL.")

        # ArXiv papers
        with st.expander("ArXiv Papers", expanded=False):
            arxiv_title = st.text_input(
                "Paper title or ArXiv ID",
                key=f"arxiv_input_{active_sid}",
                label_visibility="collapsed",
                placeholder="1706.03762  or  Attention Is All You Need",
            )
            if st.button("Load ArXiv Paper", use_container_width=True, key="btn_load_arxiv"):
                if arxiv_title.strip():
                    _process_arxiv(arxiv_title.strip(), active_sid)
                else:
                    st.warning("Enter a paper title or ArXiv ID.")

        st.divider()

        # ── Loaded Sources ─────────────────────────────────────────────
        st.markdown('<p class="sidebar-section-label">LOADED SOURCES</p>', unsafe_allow_html=True)
        _render_loaded_docs(active_sid)


def _process_uploaded_files(uploaded_files, session_id: str):
    """Process and index uploaded files into the vector store."""
    processed_key = f"processed_files_{session_id}"
    if processed_key not in st.session_state:
        st.session_state[processed_key] = set()

    with st.spinner("Processing files…"):
        for f in uploaded_files:
            if f.name in st.session_state[processed_key]:
                st.info(f"Already loaded: {f.name}")
                continue
            suffix = Path(f.name).suffix
            tmp_path = None
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                    tmp.write(f.read())
                    tmp_path = tmp.name
                docs = load_document(tmp_path)
                for doc in docs:
                    doc.metadata["title"] = Path(f.name).stem
                add_paper(docs, session_id)
                st.session_state[processed_key].add(f.name)
                st.success(f"Added: {f.name}")
            except Exception as e:
                st.error(f"Failed: {f.name} — {e}")
            finally:
                if tmp_path:
                    Path(tmp_path).unlink(missing_ok=True)
    st.rerun()


def _process_urls(urls: list[str], session_id: str):
    """Load and index web pages into the vector store."""
    with st.spinner("Loading web pages…"):
        for url in urls:
            try:
                docs = load_webpage(url)
                add_paper(docs, session_id)
                st.success(f"Loaded: {url[:60]}")
            except Exception as e:
                st.error(f"Failed: {url[:60]} — {e}")
    st.rerun()


def _process_arxiv(query: str, session_id: str):
    """Load and index an ArXiv paper into the vector store."""
    with st.spinner("Loading from ArXiv…"):
        try:
            docs = load_arxiv(query)
            add_paper(docs, session_id)
            loaded_title = docs[0].metadata.get("title") if docs else query
            st.success(f"Loaded: {loaded_title}")
        except Exception as e:
            st.error(f"Failed: {e}")
    st.rerun()


def _render_loaded_docs(session_id: str):
    """Show the list of documents currently in the vector store for this session."""
    try:
        doc_titles = list_papers(session_id)
    except Exception:
        doc_titles = None

    if doc_titles is None:
        st.caption("Could not load document list — try refreshing.")
    elif doc_titles:
        st.caption(f"{len(doc_titles)} source(s) loaded in this chat.")
        for title in doc_titles:
            st.markdown(f"· {title}")
    else:
        st.caption("0 sources loaded in this chat.")
