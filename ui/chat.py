"""Chat display components for Nova."""

import streamlit as st

from ui.styles import render_hero


def render_header(doc_count: int = 0):
    """Render the hero section header."""
    render_hero(doc_count=doc_count)
    st.divider()


def render_chat_history(messages: list[dict]):
    """Render all chat messages for the active session."""
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and "graph_state" in msg:
                with st.expander(f"📊 Graph state · turn {msg.get('turn', '?')}", expanded=False):
                    st.json(msg["graph_state"])


def render_btw_response(prompt: str, handle_btw_fn):
    """Render a /btw side-channel response (not saved to history)."""
    query = prompt.strip()[4:].strip()

    with st.chat_message("user"):
        st.markdown(prompt)
        st.caption("Side channel — not saved to session history.")

    with st.chat_message("assistant"):
        if not query:
            st.markdown("Please add a question after `/btw`, e.g. `/btw What is attention?`")
        else:
            placeholder = st.empty()
            response_text = ""
            try:
                for chunk in handle_btw_fn(query):
                    response_text += chunk
                    placeholder.markdown(response_text + "▌")
                placeholder.markdown(response_text)
            except Exception as e:
                placeholder.markdown(f"Error: {e}")
        st.caption("Side channel — not saved to session history.")


def stream_graph_response(graph, input_state: dict, config: dict) -> tuple[str, dict]:
    """Stream the graph response and return (response_text, state_snapshot)."""
    placeholder = st.empty()
    response_text = ""

    try:
        for chunk, metadata in graph.stream(input_state, config, stream_mode="messages"):
            if (
                metadata.get("langgraph_node") == "generate_answer"
                and hasattr(chunk, "content")
                and chunk.content
            ):
                response_text += chunk.content
                placeholder.markdown(response_text + "▌")
    except Exception as e:
        response_text = f"An error occurred while processing your query: {e}"

    if not response_text:
        try:
            final_values = graph.get_state(config).values
            response_text = final_values.get("answer") or "No response generated."
        except Exception:
            response_text = "No response generated."

    placeholder.markdown(response_text)

    # Get final state for debug expander
    state_snapshot = {}
    try:
        final_values = graph.get_state(config).values
        state_snapshot = _serialize_state(final_values)
    except Exception:
        pass

    return response_text, state_snapshot


def _serialize_state(values: dict) -> dict:
    """Serialize graph state for JSON display in the expander."""
    out = {}
    for k, v in values.items():
        if k == "messages":
            out[k] = [
                {
                    "type": type(m).__name__,
                    "content": (
                        m.content[:300]
                        if isinstance(m.content, str)
                        else repr(m.content)[:300]
                    ),
                }
                for m in (v or [])
            ]
        elif k == "retrieved_docs":
            out[k] = [
                {"content": d.page_content[:300], "metadata": d.metadata}
                for d in (v or [])
            ]
        else:
            out[k] = v
    return out
