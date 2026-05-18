"""UI styles and hero section for Nova."""

import streamlit as st


def inject_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&display=swap');

        /* ── Global ─────────────────────────────────────────────────────── */
        html, body, .stApp, [data-testid="stAppViewContainer"],
        [data-testid="stMain"] {
            background: linear-gradient(160deg, #f5f0e8 0%, #e8dfd2 40%, #ddd4c4 100%) !important;
            color: #3d3529 !important;
            font-family: 'Inter', sans-serif !important;
        }

        .stApp > header { background-color: transparent !important; }
        [data-testid="stHeader"] { background-color: transparent !important; }
        [data-testid="stToolbar"] { display: none !important; }

        /* ── Sidebar ────────────────────────────────────────────────────── */
        section[data-testid="stSidebar"] {
            background-color: #1a1714 !important;
            border-right: 1px solid #2a2520 !important;
        }
        /* Hide collapse button — sidebar always visible */
        button[data-testid="stSidebarCollapseButton"],
        [data-testid="stSidebar"] button[kind="header"],
        [data-testid="stSidebar"] > div:first-child > button,
        button[data-testid="stBaseButton-headerNoPadding"],
        [data-testid="collapsedControl"] {
            display: none !important;
            visibility: hidden !important;
        }
        section[data-testid="stSidebar"] {
            transform: none !important;
            min-width: 300px !important;
            width: 300px !important;
        }

        /* Sidebar text */
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] li,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] .stMarkdown {
            color: #b0a898 !important;
            font-size: 0.9rem;
        }

        /* Sidebar brand header */
        .sidebar-brand-kicker {
            color: #8a7e6e;
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 0px;
        }
        .sidebar-brand-title {
            font-family: 'Instrument Serif', serif;
            font-size: 1.6rem;
            color: #e8e1d5;
            font-style: italic;
            margin-top: 0;
            margin-bottom: 4px;
        }
        .sidebar-brand-desc {
            color: #8a7e6e;
            font-size: 0.8rem;
            line-height: 1.4;
            margin-bottom: 12px;
        }

        /* Sidebar section labels */
        .sidebar-section-label {
            color: #6b6156 !important;
            font-size: 0.7rem !important;
            font-weight: 700 !important;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-top: 8px;
            margin-bottom: 4px;
        }

        /* ── ALL Sidebar Buttons ─────────────────────────────────────── */
        section[data-testid="stSidebar"] .stButton > button {
            background-color: #2a2520 !important;
            color: #d4cec4 !important;
            border: 1px solid #3a3530 !important;
            border-radius: 8px !important;
            font-weight: 500 !important;
            font-family: 'Inter', sans-serif !important;
            padding: 0.5rem 1rem !important;
            transition: all 0.2s ease !important;
            width: 100% !important;
        }
        section[data-testid="stSidebar"] .stButton > button:hover {
            background-color: #3a3530 !important;
            border-color: #a08060 !important;
            color: #e8e1d5 !important;
        }

        /* Active session button */
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: #3a3530 !important;
            color: #e8e1d5 !important;
            border: 1px solid #5a4f40 !important;
            font-weight: 600 !important;
        }

        /* New Chat button — accent */
        section[data-testid="stSidebar"] .stButton > button[kind="primary"]:first-of-type {
            background-color: #2a2520 !important;
            border: 1px solid #3a3530 !important;
        }

        /* Delete button — narrow column in session row */
        /* Align columns vertically */
        section[data-testid="stSidebar"] [data-testid="stHorizontalBlock"] {
            align-items: center !important;
            gap: 4px !important;
        }
        /* Style the × button in the small column */
        section[data-testid="stSidebar"] [data-testid="stHorizontalBlock"] [data-testid="stColumn"]:last-child .stButton > button {
            background-color: transparent !important;
            color: #5e5750 !important;
            border: none !important;
            padding: 0.25rem 0.4rem !important;
            min-height: 0 !important;
            font-size: 1.1rem !important;
            line-height: 1 !important;
            box-shadow: none !important;
        }
        section[data-testid="stSidebar"] [data-testid="stHorizontalBlock"] [data-testid="stColumn"]:last-child .stButton > button:hover {
            color: #e05050 !important;
            background-color: #2a1515 !important;
            box-shadow: none !important;
            transform: none !important;
        }

        /* ── Sidebar Expanders ──────────────────────────────────────── */
        section[data-testid="stSidebar"] [data-testid="stExpander"] {
            background-color: #221f1a !important;
            border: 1px solid #2a2520 !important;
            border-radius: 8px !important;
        }
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary,
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary span,
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary p,
        section[data-testid="stSidebar"] [data-testid="stExpander"] details summary,
        section[data-testid="stSidebar"] [data-testid="stExpander"] details[open] summary,
        section[data-testid="stSidebar"] [data-testid="stExpander"] details[open] summary span,
        section[data-testid="stSidebar"] [data-testid="stExpander"] details[open] summary p,
        section[data-testid="stSidebar"] details summary,
        section[data-testid="stSidebar"] details[open] summary {
            color: #c4bdb0 !important;
            font-weight: 500 !important;
            font-size: 0.9rem !important;
        }
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover,
        section[data-testid="stSidebar"] details[open] summary:hover {
            color: #e8e1d5 !important;
        }
        /* Expander arrow icon */
        section[data-testid="stSidebar"] [data-testid="stExpander"] summary svg,
        section[data-testid="stSidebar"] details[open] summary svg {
            fill: #c4bdb0 !important;
            stroke: #c4bdb0 !important;
        }

        /* ── Sidebar File Uploader ──────────────────────────────────── */
        section[data-testid="stSidebar"] [data-testid="stFileUploader"],
        section[data-testid="stSidebar"] [data-testid="stFileUploader"] > div,
        section[data-testid="stSidebar"] [data-testid="stFileUploader"] > div > div,
        section[data-testid="stSidebar"] [data-testid="stFileUploader"] section,
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"],
        section[data-testid="stSidebar"] [data-testid="stFileUploader"] div[data-testid] {
            background-color: #1a1714 !important;
            color: #8a7e6e !important;
            border-color: #2a2520 !important;
        }
        section[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
            border: 1px dashed #3a3530 !important;
            border-radius: 8px !important;
        }
        section[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
            background-color: #2a2520 !important;
            color: #b0a898 !important;
            border: none !important;
        }

        /* ── Sidebar Text Inputs ────────────────────────────────────── */
        section[data-testid="stSidebar"] .stTextInput input,
        section[data-testid="stSidebar"] .stTextArea textarea {
            background-color: #1a1714 !important;
            color: #d4cec4 !important;
            border: 1px solid #2a2520 !important;
            border-radius: 8px !important;
            caret-color: #a08060 !important;
        }
        section[data-testid="stSidebar"] .stTextInput input:focus,
        section[data-testid="stSidebar"] .stTextArea textarea:focus {
            border-color: #a08060 !important;
            box-shadow: 0 0 0 2px rgba(160, 128, 96, 0.15) !important;
        }
        section[data-testid="stSidebar"] .stTextInput input::placeholder,
        section[data-testid="stSidebar"] .stTextArea textarea::placeholder {
            color: #5e5750 !important;
        }

        /* ── Sidebar Divider ────────────────────────────────────────── */
        section[data-testid="stSidebar"] hr {
            border-color: #2a2520 !important;
        }

        /* ── Hero Section (main area) ───────────────────────────────── */
        .hero-kicker {
            color: #8a7e6e;
            font-size: 0.7rem;
            font-weight: 700;
            letter-spacing: 2.5px;
            text-transform: uppercase;
            margin-bottom: 4px;
        }
        .hero-title {
            font-family: 'Instrument Serif', serif !important;
            font-size: 3.2rem !important;
            color: #2d2519 !important;
            font-weight: 400 !important;
            margin: 0 !important;
            line-height: 1.15 !important;
        }
        .hero-desc {
            color: #6b6156;
            font-size: 1rem;
            line-height: 1.6;
            margin-top: 12px;
            margin-bottom: 16px;
            max-width: 700px;
        }

        /* Feature pills */
        .hero-pills {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-bottom: 24px;
        }
        .hero-pill {
            display: inline-block;
            background: linear-gradient(135deg, #e8dfd2 0%, #ddd4c4 100%);
            color: #5a4f40;
            font-size: 0.8rem;
            font-weight: 500;
            padding: 6px 14px;
            border-radius: 20px;
            border: 1px solid #c8bfb0;
        }

        /* Info cards */
        .info-cards {
            display: flex;
            gap: 16px;
            margin-top: 8px;
            margin-bottom: 16px;
        }
        .info-card {
            flex: 1;
            background: linear-gradient(135deg, rgba(232, 223, 210, 0.6), rgba(221, 212, 196, 0.4));
            border: 1px solid #c8bfb0;
            border-left: 3px solid #8a7050;
            border-radius: 10px;
            padding: 16px 18px;
        }
        .info-card-label {
            color: #6b6156;
            font-size: 0.65rem;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-bottom: 6px;
        }
        .info-card-value {
            color: #3d3529;
            font-size: 0.9rem;
            line-height: 1.4;
        }

        /* ── Chat Messages ──────────────────────────────────────────── */
        [data-testid="stChatMessage"] {
            background-color: rgba(255, 255, 255, 0.35) !important;
            border: 1px solid #d4cec4 !important;
            border-radius: 12px !important;
            padding: 1rem 1.25rem !important;
            margin-bottom: 0.75rem !important;
            backdrop-filter: blur(4px);
        }
        [data-testid="stChatMessage"] p,
        [data-testid="stChatMessage"] li,
        [data-testid="stChatMessage"] span {
            color: #3d3529 !important;
        }
        [data-testid="stChatMessage"] strong {
            color: #5a4020 !important;
        }
        [data-testid="stChatMessage"] code {
            background-color: #e8dfd2 !important;
            color: #5a4020 !important;
            padding: 2px 6px;
            border-radius: 4px;
        }
        [data-testid="stChatMessage"] pre {
            background-color: #1a1714 !important;
            color: #d4cec4 !important;
            border: 1px solid #2a2520 !important;
            border-radius: 8px !important;
            padding: 0.75rem !important;
        }

        /* ── Chat Input ─────────────────────────────────────────────── */
        /* Force ALL wrappers transparent */
        [data-testid="stChatInput"],
        [data-testid="stChatInput"] div,
        [data-testid="stBottom"],
        [data-testid="stBottom"] div,
        .stChatInput,
        [data-testid="stBottomBlockContainer"],
        [data-testid="stBottomBlockContainer"] div,
        [data-testid="stChatInput"] form {
            background-color: transparent !important;
            background: transparent !important;
            border-color: transparent !important;
        }
        /* Make the chat input wrapper a positioning context */
        [data-testid="stChatInput"] > div,
        [data-testid="stChatInput"] > div > div {
            position: relative !important;
        }
        /* The actual textarea */
        [data-testid="stChatInput"] textarea {
            background-color: rgba(222, 215, 200, 0.65) !important;
            background: rgba(222, 215, 200, 0.65) !important;
            color: #3d3529 !important;
            border: 1.5px solid #a89880 !important;
            border-radius: 12px !important;
            caret-color: #8a7050 !important;
            font-family: 'Inter', sans-serif !important;
            font-size: 0.95rem !important;
            padding: 0.75rem 3.5rem 0.75rem 1rem !important;
            backdrop-filter: blur(10px);
            box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06) !important;
        }
        [data-testid="stChatInput"] textarea:focus {
            border-color: #8a7050 !important;
            box-shadow: 0 2px 16px rgba(138, 112, 80, 0.18) !important;
            background-color: rgba(232, 225, 213, 0.8) !important;
            background: rgba(232, 225, 213, 0.8) !important;
        }
        [data-testid="stChatInput"] textarea::placeholder {
            color: #9a9488 !important;
            font-style: italic;
        }
        /* Send button — positioned inside the text bar */
        [data-testid="stChatInput"] button {
            position: absolute !important;
            right: 12px !important;
            bottom: 12px !important;
            background-color: #3d3529 !important;
            color: #e8e1d5 !important;
            border-radius: 8px !important;
            border: none !important;
            width: 32px !important;
            height: 32px !important;
            min-height: 32px !important;
            padding: 0 !important;
            display: flex !important;
            align-items: center !important;
            justify-content: center !important;
            transition: all 0.2s ease !important;
            z-index: 10 !important;
        }
        [data-testid="stChatInput"] button:hover {
            background-color: #5a4f40 !important;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15) !important;
            color: #e8e1d5 !important;
        }
        [data-testid="stChatInput"] button:active {
            background-color: #4a4030 !important;
        }
        /* Send icon color */
        [data-testid="stChatInput"] button svg {
            fill: #e8e1d5 !important;
            stroke: #e8e1d5 !important;
            width: 16px !important;
            height: 16px !important;
        }
        [data-testid="stChatInput"] button:hover svg {
            fill: #f5efe5 !important;
            stroke: #f5efe5 !important;
        }

        /* ── Main Area Buttons ──────────────────────────────────────── */
        [data-testid="stMainBlockContainer"] .stButton > button {
            background-color: #3d3529 !important;
            color: #e8e1d5 !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 500 !important;
            padding: 0.5rem 1rem !important;
            transition: all 0.2s ease !important;
        }
        [data-testid="stMainBlockContainer"] .stButton > button:hover {
            background-color: #5a4f40 !important;
        }

        /* ── Expanders (main area) ──────────────────────────────────── */
        [data-testid="stMainBlockContainer"] [data-testid="stExpander"] {
            background-color: rgba(255, 255, 255, 0.2) !important;
            border: 1px solid #d4cec4 !important;
            border-radius: 8px !important;
        }
        [data-testid="stMainBlockContainer"] [data-testid="stExpander"] summary {
            color: #6b6156 !important;
            font-size: 0.85rem !important;
        }

        /* ── Divider (main area) ────────────────────────────────────── */
        [data-testid="stMainBlockContainer"] hr {
            border-color: #c8bfb0 !important;
        }

        /* ── Headers ────────────────────────────────────────────────── */
        h1, h2, h3 {
            color: #2d2519 !important;
            font-family: 'Inter', sans-serif !important;
        }

        /* ── Alerts ─────────────────────────────────────────────────── */
        [data-testid="stAlert"] {
            border-radius: 8px !important;
        }

        /* ── JSON viewer ────────────────────────────────────────────── */
        [data-testid="stMainBlockContainer"] pre {
            background-color: #1a1714 !important;
            color: #d4cec4 !important;
            border: 1px solid #2a2520 !important;
            border-radius: 8px !important;
        }

        /* ── Scrollbar ──────────────────────────────────────────────── */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: #c8bfb0; border-radius: 3px; }
        ::-webkit-scrollbar-thumb:hover { background: #a09888; }

        /* Sidebar scrollbar */
        section[data-testid="stSidebar"] ::-webkit-scrollbar-track { background: #1a1714; }
        section[data-testid="stSidebar"] ::-webkit-scrollbar-thumb { background: #2a2520; }

        /* ── Caption ────────────────────────────────────────────────── */
        .stCaption, [data-testid="stCaptionContainer"] {
            color: #8a7e6e !important;
            font-size: 0.8rem !important;
        }

        /* ── Spinner ────────────────────────────────────────────────── */
        [data-testid="stSpinner"] { color: #8a7050 !important; }
        [data-testid="stSpinner"] > div > span { color: #6b6156 !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero(doc_count: int = 0) -> None:
    """Render the hero section with kicker, title, description, pills, and info cards."""
    st.markdown('<p class="hero-kicker">MINIMAL RESEARCH WORKSPACE</p>', unsafe_allow_html=True)
    st.markdown('<p class="hero-title">Nova</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="hero-desc">'
        'Upload papers, ask focused questions, verify claims with live search, '
        'and keep each research thread cleanly separated in its own session.'
        '</p>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="hero-pills">'
        '<span class="hero-pill">Groq-powered chat</span>'
        '<span class="hero-pill">LangGraph orchestration</span>'
        '<span class="hero-pill">Chroma local memory</span>'
        '<span class="hero-pill">Tavily for live verification</span>'
        '</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="info-cards">'
        f'<div class="info-card">'
        f'<div class="info-card-label">Current Session</div>'
        f'<div class="info-card-value">Each chat keeps its own paper memory and history.</div>'
        f'</div>'
        f'<div class="info-card">'
        f'<div class="info-card-label">Loaded Sources</div>'
        f'<div class="info-card-value">{doc_count} sources in this session.</div>'
        f'</div>'
        f'<div class="info-card">'
        f'<div class="info-card-label">Modes</div>'
        f'<div class="info-card-value">Paper Q&A, claim verification, and lightweight /btw side chat.</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )
