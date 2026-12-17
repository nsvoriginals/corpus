import html
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
from app.style import build_stylesheet
from src.pipelines.index_pipeline import index_pdfs
from src.pipelines.query_pipeline import ask_stream
from src.vectorstore.store import load_store

st.set_page_config(page_title="Corpus", layout="wide", initial_sidebar_state="auto")

HERO = (
    '<div class="hero">'
    '<div class="hero-kicker">PDF Q&amp;A grounded in your sources</div>'
    '<div class="hero-title" role="heading" aria-level="1">'
    '<span class="line"><span style="--i:0">Ask</span></span>'
    '<span class="line ghost"><span style="--i:1">your</span></span>'
    '<span class="line loud"><span style="--i:2">documents.</span></span>'
    '</div>'
    '<p class="hero-sub">Drop your PDFs in the sidebar, index them, then ask. '
    'Every answer comes with the <span class="hl">page numbers</span> it was drawn from.</p>'
    '</div>'
)

THINKING = (
    '<div class="thinking"><i></i><i></i><i></i>'
    '<span>Reading your documents</span></div>'
)


def _initial_theme() -> str:
    try:
        mode = st.context.theme.type
        if mode in ("light", "dark"):
            return mode
    except Exception:
        pass
    return "light"


def _toggle_theme() -> None:
    st.session_state.theme = "light" if st.session_state.theme == "dark" else "dark"


def _clean(text) -> str:
    return html.escape(" ".join(str(text).split()))


def render_query(q: str, fresh: bool = False) -> None:
    safe = html.escape(q).replace("\n", "<br>")
    cls = "q-row fresh" if fresh else "q-row"
    st.markdown(
        f'<div class="{cls}"><div class="q-bubble">{safe}</div></div>',
        unsafe_allow_html=True,
    )


def render_sources(sources) -> None:
    if not sources:
        return
    with st.expander(f"Sources used ({len(sources)})"):
        for c in sources:
            meta = getattr(c, "metadata", {}) or {}
            st.markdown(
                f'<div class="src"><span class="chip">'
                f'{_clean(meta.get("source_file", "unknown"))} &nbsp;p.{_clean(meta.get("page_label", "?"))}'
                f'</span><p>{_clean(c.page_content[:400])}</p></div>',
                unsafe_allow_html=True,
            )


st.session_state.setdefault("theme", _initial_theme())
st.session_state.setdefault("chat", [])
mode = st.session_state.theme
st.markdown(f"<style>{build_stylesheet(mode)}</style>", unsafe_allow_html=True)

# Vertical tab pinned to the right edge; label names the mode you will switch to.
st.button(
    "Light mode" if mode == "dark" else "Dark mode",
    key="theme_btn",
    on_click=_toggle_theme,
    help="Switch between dark and light",
)

with st.sidebar:
    st.markdown('<div class="brand">Corpus<i>.</i></div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="tagline">Your documents, answering back.</div>',
        unsafe_allow_html=True,
    )

    api_key = st.text_input(
        "Groq API key",
        type="password",
        value=os.environ.get("GROQ_API_KEY", ""),
        placeholder="gsk_...",
    )
    uploaded = st.file_uploader("Your PDFs", type="pdf", accept_multiple_files=True)
    index_clicked = st.button("Index documents", key="index_btn", disabled=not uploaded)

    if index_clicked and uploaded:
        with tempfile.TemporaryDirectory() as tmp:
            for f in uploaded:
                (Path(tmp) / Path(f.name).name).write_bytes(f.getbuffer())
            with st.spinner("Indexing documents..."):
                try:
                    st.session_state.store = index_pdfs(tmp)
                    st.success(f"Indexed {len(uploaded)} file(s)")
                except Exception as e:
                    st.error(f"Indexing failed: {e}")

    if st.session_state.chat:
        st.button(
            "Clear chat",
            key="clear_btn",
            on_click=lambda: st.session_state.chat.clear(),
        )

if "store" not in st.session_state:
    with st.spinner("Loading embedding model..."):
        st.session_state.store = load_store()

q = st.chat_input("Ask your documents anything")

if not st.session_state.chat and not (q and api_key):
    st.markdown(HERO, unsafe_allow_html=True)

for i, turn in enumerate(st.session_state.chat):
    render_query(turn["q"])
    with st.container(key=f"answer_{i}"):
        st.markdown(turn["a"])
        render_sources(turn.get("sources"))

if q:
    if not api_key:
        st.warning("Add your Groq API key in the sidebar to start asking.")
    else:
        render_query(q, fresh=True)
        idx = len(st.session_state.chat)
        answer, sources, ok = "", [], False
        with st.container(key=f"answer_{idx}"):
            wait = st.empty()
            wait.markdown(THINKING, unsafe_allow_html=True)
            try:
                stream, found = ask_stream(q, st.session_state.store, api_key)
                sources = list(found)
                wait.empty()
                answer = st.write_stream(stream)
                ok = True
            except Exception as e:
                wait.empty()
                st.error(f"Generation failed: {e}")
            if ok:
                render_sources(sources)
        if ok and answer:
            st.session_state.chat.append(
                {
                    "q": q,
                    "a": answer if isinstance(answer, str) else str(answer),
                    "sources": sources,
                }
            )
