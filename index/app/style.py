"""Subtle, low-noise styling for the Corpus Streamlit app."""

import streamlit as st

_CSS = """
:root {
  --corpus-accent: #4f46e5;
  --corpus-accent-soft: #eef2ff;
  --corpus-border: #e4e7ef;
  --corpus-muted: #6b7280;
  --corpus-card: #ffffff;
  --corpus-text: #1f2430;
  --corpus-shadow: 0 1px 2px rgba(16, 24, 40, 0.04), 0 8px 24px rgba(16, 24, 40, 0.05);
  --corpus-radius: 14px;
}

html, body, [class*="css"] {
  font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
}

.stApp {
  background:
    radial-gradient(1200px 500px at 15% -10%, rgba(79, 70, 229, 0.06), transparent 60%),
    radial-gradient(900px 400px at 100% 0%, rgba(14, 165, 233, 0.05), transparent 55%),
    #f6f7fb;
}

/* Collapse the default chrome */
header[data-testid="stHeader"], footer { visibility: hidden; height: 0; }
#MainMenu { visibility: hidden; }

.block-container {
  max-width: 920px;
  padding-top: 2.4rem;
  padding-bottom: 7rem;
}

/* Header */
.corpus-header { margin-bottom: 1.6rem; }
.corpus-header h1 {
  font-size: 1.85rem;
  font-weight: 700;
  letter-spacing: -0.025em;
  margin: 0 0 0.25rem 0;
  background: linear-gradient(96deg, #1f2430 20%, #4f46e5 100%);
  -webkit-background-clip: text;
  background-clip: text;
  -webkit-text-fill-color: transparent;
}
.corpus-header p {
  margin: 0;
  color: var(--corpus-muted);
  font-size: 0.92rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
  background: rgba(255, 255, 255, 0.82);
  backdrop-filter: blur(10px);
  border-right: 1px solid var(--corpus-border);
}
section[data-testid="stSidebar"] > div {
  padding-top: 1.5rem;
}
section[data-testid="stSidebar"] .stButton > button {
  width: 100%;
  border-radius: 10px;
  border: 1px solid transparent;
  background: var(--corpus-accent);
  color: #fff;
  font-weight: 600;
  padding: 0.5rem 0.9rem;
  transition: background-color 0.18s ease, transform 0.18s ease, box-shadow 0.18s ease;
}
section[data-testid="stSidebar"] .stButton > button:hover {
  background: #4338ca;
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(79, 70, 229, 0.22);
}
section[data-testid="stSidebar"] .stButton > button:active {
  transform: translateY(0);
  box-shadow: none;
}

/* Inputs */
.stTextInput input,
.stChatInput textarea {
  border-radius: 10px !important;
}
.stTextInput input:focus {
  border-color: var(--corpus-accent) !important;
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.12) !important;
}
[data-testid="stFileUploaderDropzone"] {
  border-radius: var(--corpus-radius);
  border: 1px dashed #cfd5e3;
  background: #fbfcff;
  transition: border-color 0.18s ease, background-color 0.18s ease;
}
[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--corpus-accent);
  background: var(--corpus-accent-soft);
}

/* Chat area */
[data-testid="stChatMessage"] {
  background: transparent;
  padding: 0.15rem 0;
  animation: corpus-fade-up 0.26s ease both;
}
/* Remove the default round avatar bubbles */
[data-testid^="stChatMessageAvatar"],
[data-testid="chatAvatarIcon-user"],
[data-testid="chatAvatarIcon-assistant"] {
  display: none !important;
}
[data-testid="stChatMessage"] > div:first-child {
  gap: 0 !important;
}
[data-testid="stChatMessageContent"] {
  border-radius: var(--corpus-radius);
  padding: 0.85rem 1.05rem;
  line-height: 1.6;
  font-size: 0.95rem;
  border: 1px solid var(--corpus-border);
  background: var(--corpus-card);
  box-shadow: var(--corpus-shadow);
  max-width: 100%;
}
/* User bubble: soft accent */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
  background: var(--corpus-accent-soft);
  border-color: #dfe3ff;
}
[data-testid="stChatMessageContent"] p { margin-bottom: 0.45rem; }
[data-testid="stChatMessageContent"] p:last-child { margin-bottom: 0; }

/* Sources */
[data-testid="stExpander"] {
  border: 1px solid var(--corpus-border);
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.65);
  overflow: hidden;
  transition: border-color 0.18s ease, background-color 0.18s ease;
}
[data-testid="stExpander"]:hover {
  border-color: #c9cfdf;
  background: rgba(255, 255, 255, 0.9);
}
[data-testid="stExpander"] summary {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--corpus-muted);
}
[data-testid="stExpander"] .stCaption {
  color: var(--corpus-accent);
  font-weight: 600;
  letter-spacing: 0.01em;
}
[data-testid="stExpander"] pre {
  white-space: pre-wrap;
  word-break: break-word;
  font-size: 0.82rem;
  line-height: 1.5;
  border-radius: 10px;
}

/* Chat input */
[data-testid="stBottom"] > div {
  background: transparent;
}
[data-testid="stChatInput"] {
  border-radius: 14px;
  border: 1px solid var(--corpus-border);
  background: rgba(255, 255, 255, 0.92);
  box-shadow: 0 6px 24px rgba(16, 24, 40, 0.07);
  backdrop-filter: blur(8px);
  transition: border-color 0.18s ease, box-shadow 0.18s ease;
}
[data-testid="stChatInput"]:focus-within {
  border-color: var(--corpus-accent);
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.12), 0 6px 24px rgba(16, 24, 40, 0.07);
}
[data-testid="stChatInput"] textarea {
  box-shadow: none !important;
}
/* Subtle square-ish send button instead of a big round pill */
[data-testid="stChatInputSubmitButton"] {
  border-radius: 10px !important;
  width: 2rem !important;
  height: 2rem !important;
  min-width: 2rem !important;
  background: var(--corpus-accent) !important;
  color: #fff !important;
  transition: background-color 0.18s ease, transform 0.18s ease;
}
[data-testid="stChatInputSubmitButton"]:hover {
  background: #4338ca !important;
  transform: translateY(-1px);
}

/* Empty state */
.corpus-empty {
  text-align: center;
  color: var(--corpus-muted);
  padding: 2.6rem 1rem 1.2rem;
  animation: corpus-fade-up 0.35s ease both;
}
.corpus-empty .dot {
  display: inline-block;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: var(--corpus-accent);
  margin-right: 0.5rem;
  animation: corpus-pulse 2.2s ease-in-out infinite;
}
.corpus-empty strong { color: var(--corpus-text); }

@keyframes corpus-fade-up {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes corpus-pulse {
  0%, 100% { opacity: 0.35; transform: scale(0.9); }
  50% { opacity: 1; transform: scale(1.05); }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
  }
}
"""


def apply_style() -> None:
    st.markdown(f"<style>{_CSS}</style>", unsafe_allow_html=True)
