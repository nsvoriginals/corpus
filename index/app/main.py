import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
from app.style import apply_style
from src.pipelines.index_pipeline import index_pdfs
from src.pipelines.query_pipeline import ask_stream
from src.vectorstore.store import load_store

st.set_page_config(page_title="Corpus", page_icon="📄", layout="wide")
apply_style()

st.markdown(
    """
    <div class="corpus-header">
      <h1>Corpus</h1>
      <p>Ask your PDFs anything — answers grounded in your documents, with sources.</p>
    </div>
    """,
    unsafe_allow_html=True,
)


def render_sources(sources):
    with st.expander("Sources"):
        for c in sources:
            st.caption(
                f"{c.metadata.get('source_file')} · p.{c.metadata.get('page_label')}"
            )
            st.text(c.page_content[:400])


api_key = st.sidebar.text_input(
    "Groq API key",
    type="password",
    value=os.environ.get("GROQ_API_KEY", ""),
)

uploaded = st.sidebar.file_uploader(
    "Upload PDFs", type="pdf", accept_multiple_files=True
)
if uploaded and st.sidebar.button("Index"):
    with tempfile.TemporaryDirectory() as tmp:
        for f in uploaded:
            (Path(tmp) / Path(f.name).name).write_bytes(f.getbuffer())
        with st.spinner("Indexing…"):
            try:
                st.session_state.store = index_pdfs(tmp)
                st.sidebar.success(f"Indexed {len(uploaded)} file(s)")
            except Exception as e:
                st.sidebar.error(f"Indexing failed: {e}")

if "store" not in st.session_state:
    with st.spinner("Loading embedding model…"):
        st.session_state.store = load_store()

if "messages" not in st.session_state:
    st.session_state.messages = []

if not st.session_state.messages:
    st.markdown(
        """
        <div class="corpus-empty">
          <span class="dot"></span>
          <strong>No messages yet.</strong> Upload PDFs in the sidebar, then ask a question below.
        </div>
        """,
        unsafe_allow_html=True,
    )

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("sources"):
            render_sources(msg["sources"])

q = st.chat_input("Ask about your PDFs...")
if q:
    if not api_key:
        st.warning("Enter your Groq API key in the sidebar.")
    else:
        st.session_state.messages.append({"role": "user", "content": q})
        with st.chat_message("user"):
            st.markdown(q)

        with st.chat_message("assistant"):
            stream, sources = ask_stream(q, st.session_state.store, api_key)
            try:
                answer = st.write_stream(stream)
            except Exception as e:
                answer = f"Generation failed: {e}"
                st.error(answer)
            if sources:
                render_sources(sources)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer, "sources": sources}
        )
