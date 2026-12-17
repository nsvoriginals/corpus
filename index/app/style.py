"""Design system for Corpus: Hermes orange, black and white clouds, Sterion display type.

Exposes the palette, the embedded font face, and the stylesheet for both modes.
No emojis, no tilt/rotation effects.
"""

import base64
from functools import lru_cache
from pathlib import Path

FONT_FILE = "Sterion-BLLld.ttf"

THEMES = {
    "light": {
        "bg": "#F2F1EE",
        "cloud-1": "#FFFFFF",
        "cloud-2": "#E2E0DB",
        "cloud-3": "#CFCDC7",
        "glow": "rgba(242,106,27,.15)",
        "fade": "rgba(242,241,238,.94)",
        "glass": "rgba(255,255,255,.78)",
        "glass2": "rgba(246,245,242,.9)",
        "solid": "#FFFFFF",
        "ink": "#111111",
        "muted": "#66635D",
        "line": "#111111",
        "line-soft": "rgba(17,17,17,.16)",
        "shadow": "#111111",
        "orange": "#F26A1B",
        "orange-deep": "#C24E0A",
        "orange-soft": "#FFD9BF",
        "on-orange": "#111111",
        "mark": "#FFC9A0",
        "chip": "#FFE2CD",
        "scheme": "light",
    },
    "dark": {
        "bg": "#0A0A0B",
        "cloud-1": "#1D1D21",
        "cloud-2": "#29292E",
        "cloud-3": "#101012",
        "glow": "rgba(255,122,43,.13)",
        "fade": "rgba(10,10,11,.94)",
        "glass": "rgba(22,22,25,.76)",
        "glass2": "rgba(34,34,38,.86)",
        "solid": "#161619",
        "ink": "#F1EFEA",
        "muted": "#A19E97",
        "line": "#6F6C66",
        "line-soft": "rgba(241,239,234,.16)",
        "shadow": "#8F3F0F",
        "orange": "#FF7A2B",
        "orange-deep": "#B8460A",
        "orange-soft": "#3B1F0F",
        "on-orange": "#0A0A0B",
        "mark": "#7A3A12",
        "chip": "#3A2112",
        "scheme": "dark",
    },
}

FONTS = (
    "@import url('https://fonts.googleapis.com/css2?"
    "family=Hanken+Grotesk:wght@400;500;600;700;800"
    "&family=Newsreader:ital,opsz,wght@0,6..72,300..800;1,6..72,300..800"
    "&display=swap');"
)

BASE_CSS = r"""
:root {
  --display: 'Sterion', 'Hanken Grotesk', system-ui, sans-serif;
  --ui: 'Hanken Grotesk', system-ui, sans-serif;
  --read: 'Newsreader', Georgia, serif;
  /* tune these three if Sterion runs wider or narrower than expected */
  --hero-size: clamp(3rem, 7.6vw, 7.2rem);
  --query-size: clamp(1.55rem, 2.8vw, 2.4rem);
  --brand-size: 3.4rem;
}

/* ---- canvas: drifting black and white clouds ---- */
html {
  background: var(--bg); transition: background-color .45s ease;
  overflow-x: hidden; -webkit-text-size-adjust: 100%;
}
body {
  background: transparent !important; overflow-x: hidden;
  -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale;
  text-rendering: optimizeLegibility;
}
.stApp { overflow-x: clip; }
body::before, body::after {
  content: ""; position: fixed; inset: -25%; z-index: -1;
  pointer-events: none; will-change: transform;
}
body::before {
  background:
    radial-gradient(ellipse 30% 26% at 18% 24%, var(--cloud-1), transparent),
    radial-gradient(ellipse 26% 22% at 72% 14%, var(--cloud-2), transparent),
    radial-gradient(ellipse 34% 28% at 58% 74%, var(--cloud-1), transparent),
    radial-gradient(ellipse 24% 22% at 8% 82%, var(--cloud-3), transparent);
  animation: drift-a 58s ease-in-out infinite alternate;
}
body::after {
  background:
    radial-gradient(ellipse 28% 24% at 88% 40%, var(--cloud-3), transparent),
    radial-gradient(ellipse 30% 26% at 34% 60%, var(--cloud-2), transparent),
    radial-gradient(ellipse 26% 22% at 84% 86%, var(--glow), transparent),
    radial-gradient(ellipse 22% 18% at 40% 6%, var(--glow), transparent);
  animation: drift-b 76s ease-in-out infinite alternate;
}

/* ---- Streamlit shell: force our palette onto every native surface ---- */
.stApp {
  --background-color: var(--bg);
  --secondary-background-color: var(--solid);
  --text-color: var(--ink);
  --primary-color: var(--orange);
  --border-color: var(--line);
  color: var(--ink);
  font-family: var(--ui);
}
.stApp,
.stApp [data-testid="stAppViewContainer"],
.stApp [data-testid="stMain"],
.stApp [data-testid="stMainBlockContainer"],
.stApp .block-container {
  background: transparent !important;
  color: var(--ink);
}
.stApp button, .stApp input, .stApp textarea { font-family: var(--ui); }
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stText"] {
  color: var(--ink);
}
.stApp ::selection { background: var(--orange); color: var(--on-orange); }
.stApp :focus-visible { outline: 3px solid var(--orange); outline-offset: 3px; }
#MainMenu, footer, [data-testid="stAppDeployButton"], [data-testid="stDecoration"] { display: none !important; }
.stApp [data-testid="stHeader"] {
  display: flex !important; visibility: visible !important;
  background: transparent !important; box-shadow: none; z-index: 1000;
  pointer-events: auto !important;
}
.stApp [data-testid="stHeader"] button,
.stApp [data-testid="stSidebarHeader"] button { color: var(--ink); }
.stApp .block-container { max-width: 1040px; padding: 3rem 4.5rem 9rem 2.5rem; }

/* sidebar open/close controls: always visible, labelled, never icon-only */
.stApp [data-testid="stExpandSidebarButton"],
.stApp [data-testid="stSidebarCollapsedControl"] button,
.stApp [data-testid="stSidebarCollapseButton"] button {
  display: inline-flex !important; align-items: center; justify-content: center; gap: .45rem;
  visibility: visible !important; opacity: 1 !important; pointer-events: auto !important;
  min-width: 44px; min-height: 40px; padding: .4rem .7rem !important;
  background: var(--solid) !important; color: var(--ink) !important;
  border: 2.5px solid var(--line) !important; border-radius: 12px !important;
  box-shadow: 4px 4px 0 var(--shadow) !important;
  font-family: var(--ui) !important; font-weight: 800 !important; font-size: .88rem !important;
  transition: background-color .2s ease, transform .2s ease, box-shadow .2s ease;
}
.stApp [data-testid="stExpandSidebarButton"]::after {
  content: "Documents"; color: var(--ink); font-family: var(--ui);
  font-weight: 800; font-size: .88rem; line-height: 1;
}
.stApp [data-testid="stExpandSidebarButton"]:hover,
.stApp [data-testid="stSidebarCollapsedControl"] button:hover,
.stApp [data-testid="stSidebarCollapseButton"] button:hover {
  background: var(--chip) !important; color: var(--ink) !important;
  transform: translateY(-1px);
}
.stApp [data-testid="stExpandSidebarButton"] svg,
.stApp [data-testid="stExpandSidebarButton"] span,
.stApp [data-testid="stSidebarCollapseButton"] button svg,
.stApp [data-testid="stSidebarCollapseButton"] button span,
.stApp [data-testid="stSidebarCollapsedControl"] button svg,
.stApp [data-testid="stSidebarCollapsedControl"] button span {
  color: var(--ink) !important; fill: currentColor !important;
  opacity: 1 !important;
}

/* ---- sidebar panel ---- */
.stApp [data-testid="stSidebar"] {
  background: var(--glass) !important;
  -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px);
  border-right: 2.5px solid var(--line);
  transition: background-color .35s ease, border-color .35s ease;
}
.stApp [data-testid="stSidebar"] > div:first-child,
.stApp [data-testid="stSidebar"] [data-testid="stSidebarContent"],
.stApp [data-testid="stSidebar"] [data-testid="stSidebarUserContent"] {
  background: transparent !important;
}
.stApp [data-testid="stSidebarHeader"] { height: auto; padding: .5rem 1rem 0; }
.stApp [data-testid="stSidebarUserContent"] { padding-top: 0; }

.brand {
  font-family: var(--display); font-weight: 400; font-synthesis: none;
  font-size: var(--brand-size); line-height: 1; letter-spacing: 0;
  color: var(--ink); animation: drop .7s cubic-bezier(.2, 1, .3, 1) both;
}
.brand i { font-style: normal; color: var(--orange); }
.tagline { color: var(--muted); font-size: 1rem; line-height: 1.3; margin: .3rem 0 1.4rem; }

/* ---- inputs ---- */
.stApp [data-testid="stWidgetLabel"] p { font-weight: 700; font-size: 1.05rem; }
.stApp [data-baseweb="input"] {
  background: var(--solid); border: 2.5px solid var(--line); border-radius: 14px;
  box-shadow: 4px 4px 0 var(--shadow);
  transition: transform .18s ease, box-shadow .18s ease, background-color .35s ease;
}
.stApp [data-baseweb="input"]:focus-within {
  transform: translateY(-2px); box-shadow: 5px 6px 0 var(--orange); border-color: var(--line);
}
.stApp [data-baseweb="base-input"] { background: transparent !important; }
.stApp [data-baseweb="input"] input {
  color: var(--ink); font-weight: 600; font-size: 1rem; caret-color: var(--orange);
  -webkit-text-fill-color: var(--ink);
}
.stApp [data-baseweb="input"] input::placeholder { color: var(--muted); opacity: 1; font-weight: 500; }
.stApp [data-baseweb="input"] button { background: transparent; color: var(--ink); }
.stApp [data-baseweb="input"] svg { fill: var(--muted); }

/* ---- upload dropzone (subtle lift only, no tilt) ---- */
.stApp [data-testid="stFileUploaderDropzone"] {
  background: var(--glass2) !important;
  border: 2.5px dashed var(--line); border-radius: 22px;
  min-height: 190px; padding: 1.4rem 1rem; gap: .8rem;
  flex-direction: column; justify-content: center; align-items: center;
  transition: transform .22s ease, border-color .22s ease, box-shadow .22s ease, background-color .35s ease;
}
.stApp [data-testid="stFileUploaderDropzone"]:hover {
  transform: translateY(-2px);
  border-color: var(--orange); box-shadow: 5px 6px 0 var(--orange);
}
.stApp [data-testid="stFileUploaderDropzoneInstructions"] {
  flex-direction: column; align-items: center; text-align: center; gap: .3rem;
}
.stApp [data-testid="stFileUploaderDropzoneInstructions"] span { color: var(--ink) !important; font-weight: 700; font-size: 1.1rem; }
.stApp [data-testid="stFileUploaderDropzoneInstructions"] small { color: var(--muted) !important; }
.stApp [data-testid="stFileUploaderDropzone"] svg { color: var(--orange); fill: var(--orange); width: 42px; height: 42px; }
.stApp [data-testid="stFileUploaderDropzone"] button {
  background: var(--ink); color: var(--bg); border: none; border-radius: 999px;
  font-weight: 700; padding: .45rem 1.2rem; transition: background-color .2s ease, transform .2s ease;
}
.stApp [data-testid="stFileUploaderDropzone"] button:hover {
  background: var(--orange); color: var(--on-orange); transform: translateY(-1px);
}
.stApp [data-testid="stFileUploaderFile"] {
  background: var(--glass2) !important; border: 2px solid var(--line) !important;
  border-radius: 12px; padding: .3rem .6rem; color: var(--ink);
}
.stApp [data-testid="stFileUploaderFileName"] { color: var(--ink) !important; font-weight: 600; }
.stApp [data-testid="stFileUploaderFile"] small { color: var(--muted) !important; }
.stApp [data-testid="stFileUploaderFile"] svg { fill: var(--ink); color: var(--ink); }

/* ---- buttons ---- */
.stApp .stButton > button {
  background: var(--orange); color: var(--on-orange);
  border: 2.5px solid var(--line); border-radius: 16px;
  padding: .7rem 1.2rem; box-shadow: 5px 5px 0 var(--shadow);
  font-weight: 800; font-size: 1.1rem; letter-spacing: -.005em;
  transition: transform .18s ease, box-shadow .18s ease, background-color .2s ease;
}
.stApp .stButton > button p { color: inherit; font-size: inherit; font-weight: inherit; margin: 0; }
.stApp .stButton > button:hover:not(:disabled) {
  transform: translateY(-2px); box-shadow: 6px 7px 0 var(--shadow);
  border-color: var(--line); color: var(--on-orange);
}
.stApp .stButton > button:active:not(:disabled) {
  transform: translate(3px, 3px); box-shadow: 1px 1px 0 var(--shadow);
}
.stApp .stButton > button:disabled { opacity: .4; box-shadow: none; cursor: not-allowed; }
.stApp .st-key-index_btn, .stApp .st-key-index_btn button { width: 100%; }
.stApp .st-key-clear_btn button {
  background: transparent; color: var(--ink); box-shadow: none;
  font-size: .95rem; padding: .4rem .9rem; border-width: 2px;
}
.stApp .st-key-clear_btn button:hover:not(:disabled) {
  background: var(--mark); box-shadow: none; transform: none; color: var(--ink);
}

/* ---- theme tab: vertical, glued to the right edge, centred on screen ---- */
.stApp .st-key-theme_btn {
  position: fixed; right: 0; top: 50%; transform: translateY(-50%);
  z-index: 1000; width: auto; margin: 0;
}
.stApp .st-key-theme_btn .stButton { width: auto; }
.stApp .st-key-theme_btn button {
  writing-mode: vertical-rl; display: flex; align-items: center; justify-content: center; gap: .8rem;
  padding: 1.35rem .8rem; min-height: 0;
  background: var(--solid); color: var(--ink);
  border: 2.5px solid var(--line); border-right: none; border-radius: 18px 0 0 18px;
  box-shadow: -4px 4px 0 var(--shadow);
  font-weight: 700; font-size: .95rem; letter-spacing: .06em;
  transition: transform .25s ease, background-color .25s ease, color .25s ease, box-shadow .25s ease;
}
.stApp .st-key-theme_btn button p { font-size: inherit; letter-spacing: inherit; line-height: 1; }
.stApp .st-key-theme_btn button::before {
  content: ""; width: 16px; height: 16px; border-radius: 50%;
  border: 2.5px solid currentColor;
  background: linear-gradient(90deg, currentColor 50%, transparent 50%);
  transition: background-color .25s ease, border-color .25s ease;
}
.stApp .st-key-theme_btn button:hover:not(:disabled) {
  transform: translateX(-5px); background: var(--orange); color: var(--on-orange);
  box-shadow: -6px 6px 0 var(--shadow);
}
.stApp .st-key-theme_btn button:active:not(:disabled) { transform: translateX(-2px); }

/* ---- alerts, spinner, expanders, generic surfaces ---- */
.stApp [data-testid="stAlert"] {
  border: 2.5px solid var(--line); border-radius: 16px;
  background: var(--glass2) !important; box-shadow: 4px 4px 0 var(--shadow);
}
.stApp [data-testid="stAlertContainer"] { background: transparent !important; }
.stApp [data-testid="stAlert"] * { color: var(--ink); }
.stApp [data-testid="stSpinner"] * { color: var(--ink); }
.stApp [data-testid="stSpinner"] i { border-color: var(--orange) !important; }
.stApp [data-testid="stExpander"] {
  border: 2.5px solid var(--line); border-radius: 16px;
  background: var(--glass2) !important; overflow: hidden; margin-top: .6rem;
}
.stApp [data-testid="stExpander"] details,
.stApp [data-testid="stExpanderDetails"] { background: transparent !important; border: none !important; color: var(--ink); }
.stApp [data-testid="stExpander"] summary {
  font-weight: 700; font-size: 1.05rem; color: var(--ink); transition: background-color .2s ease;
}
.stApp [data-testid="stExpander"] summary:hover { background: var(--chip); color: var(--ink); }
.stApp [data-testid="stExpander"] summary svg { color: var(--ink); fill: var(--ink); }
.stApp [data-testid="stMarkdownContainer"] pre,
.stApp [data-testid="stMarkdownContainer"] code {
  background: var(--glass2); color: var(--ink); border: 1.5px solid var(--line-soft);
  border-radius: 8px;
}

/* ---- hero (empty state): the one loud moment, no disc, no tilt ---- */
.hero { position: relative; padding: 1.5rem 0 1rem; }
.hero-kicker {
  display: flex; align-items: center; gap: .7rem;
  font-family: var(--ui); font-weight: 800; font-size: .78rem;
  letter-spacing: .18em; text-transform: uppercase; color: var(--muted);
  margin-bottom: 1.1rem; animation: fade .6s ease both;
}
.hero-kicker::before {
  content: ""; width: 34px; height: 3px; background: var(--orange); border-radius: 2px;
}
.hero-title {
  font-family: var(--display); font-weight: 400; font-synthesis: none;
  font-size: var(--hero-size); line-height: 1; letter-spacing: 0; color: var(--ink);
}
.hero-title .line { display: block; clip-path: inset(0 -50vw -.14em -.1em); }
.hero-title .line > span {
  display: block; animation: rise 1s cubic-bezier(.2, .9, .2, 1) both;
  animation-delay: calc(var(--i) * 120ms);
}
.hero-title .ghost { color: transparent; -webkit-text-stroke: 2.5px var(--ink); }
.hero-title .loud { color: var(--orange); }
.hero-sub {
  font-family: var(--read); font-size: 1.5rem; line-height: 1.45;
  color: var(--muted); max-width: 36ch; margin-top: 1.8rem;
  padding-left: 1rem; border-left: 3px solid var(--orange);
  animation: fade .8s .5s ease both;
}
.hl {
  color: var(--ink);
  background: linear-gradient(var(--mark), var(--mark)) no-repeat 0 92% / 0% 44%;
  animation: sweep .8s 1.1s ease-out forwards;
}

/* ---- conversation ---- */
.q-row { display: flex; justify-content: flex-end; margin: 2.2rem 0 1.8rem; }
.q-row.fresh { animation: pop .45s cubic-bezier(.2, 1, .4, 1) both; }
.q-bubble {
  max-width: 82%; background: var(--orange); color: var(--on-orange);
  font-family: var(--display); font-weight: 400; font-synthesis: none;
  font-size: var(--query-size); line-height: 1.12; letter-spacing: 0;
  padding: 1rem 1.6rem 1.1rem; border: 2.5px solid var(--line);
  border-radius: 30px 30px 6px 30px; box-shadow: 7px 7px 0 var(--shadow);
  overflow-wrap: anywhere;
}

.stApp [class*="st-key-answer_"] {
  position: relative; max-width: 88%;
  background: var(--glass) !important; border: 2.5px solid var(--line);
  -webkit-backdrop-filter: blur(14px) saturate(1.1); backdrop-filter: blur(14px) saturate(1.1);
  border-radius: 6px 30px 30px 30px; box-shadow: 7px 7px 0 var(--shadow);
  padding: 2rem 2rem 1.4rem; margin: 1.4rem 0 2.4rem;
  transition: background-color .35s ease, border-color .35s ease;
}
/* name tag */
.stApp [class*="st-key-answer_"]::before {
  content: "Corpus"; position: absolute; top: -18px; left: 24px;
  background: var(--ink); color: var(--bg);
  font-family: var(--display); font-weight: 400; font-synthesis: none;
  font-size: 1.05rem; padding: .15rem .9rem .2rem;
  border: 2.5px solid var(--line); border-radius: 999px;
}
/* bookmark ribbon: answers point back to pages */
.stApp [class*="st-key-answer_"]::after {
  content: ""; position: absolute; top: -2.5px; right: 36px; width: 18px; height: 46px;
  background: var(--orange); border: 2.5px solid var(--line); border-top: none;
  border-radius: 0 0 4px 4px;
  clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 80%, 0 100%);
}
.stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] p,
.stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] li {
  font-family: var(--read); font-size: 1.3rem; line-height: 1.62; font-weight: 420; color: var(--ink);
}
.stApp [class*="st-key-answer_"] strong { font-weight: 700; }
.stApp [class*="st-key-answer_"] code {
  background: var(--glass2); color: var(--ink); border: 1.5px solid var(--line-soft);
  border-radius: 6px; padding: .05em .35em; font-size: .9em;
}

/* thinking dots (retrieval in progress) */
.thinking { display: flex; align-items: center; gap: .45rem; color: var(--muted); font-weight: 600; font-size: 1.05rem; padding: .4rem 0; }
.thinking i { width: 14px; height: 14px; border-radius: 50%; border: 2px solid var(--line); animation: bounce 1.1s ease-in-out infinite; }
.thinking i:nth-child(1) { background: var(--orange); }
.thinking i:nth-child(2) { background: var(--ink); animation-delay: .15s; }
.thinking i:nth-child(3) { background: var(--solid); animation-delay: .3s; }
.thinking span { margin-left: .5rem; }

/* sources */
.src { padding: .2rem 0 1rem; }
.chip {
  display: inline-block; background: var(--chip); color: var(--ink);
  font-weight: 700; font-size: .95rem; padding: .15rem .75rem;
  border: 2px solid var(--line); border-radius: 999px; margin-bottom: .5rem;
}
.src p { font-family: var(--read); font-size: 1.05rem; line-height: 1.5; color: var(--muted) !important; margin: 0; }

/* ---- question bar (bottom) ---- */
.stApp [data-testid="stBottom"] {
  background: linear-gradient(to top, var(--fade) 62%, transparent) !important;
}
.stApp [data-testid="stBottom"] > div { background: transparent !important; }
.stApp [data-testid="stBottomBlockContainer"] {
  max-width: 1040px; padding: 1rem 4.5rem 1.6rem 2.5rem; background: transparent !important;
}
.stApp [data-testid="stChatInput"] {
  background: var(--solid) !important; border: 2.5px solid var(--line); border-radius: 22px;
  box-shadow: 6px 6px 0 var(--shadow); padding: .25rem;
  transition: transform .18s ease, box-shadow .18s ease, background-color .35s ease;
}
.stApp [data-testid="stChatInput"]:focus-within {
  transform: translateY(-2px); box-shadow: 7px 8px 0 var(--line-soft);
  border-color: var(--line) !important; outline: none !important;
}
.stApp [data-testid="stChatInput"]:focus,
.stApp [data-testid="stChatInput"]:focus-visible,
.stApp [data-testid="stChatInput"] textarea:focus,
.stApp [data-testid="stChatInput"] textarea:focus-visible,
.stApp [data-testid="stChatInput"] [data-baseweb="textarea"]:focus,
.stApp [data-testid="stChatInput"] [data-baseweb="textarea"]:focus-within,
.stApp [data-testid="stChatInput"] [data-baseweb="base-input"]:focus-within {
  outline: none !important; border-color: transparent !important;
  box-shadow: none !important;
}
.stApp [data-testid="stChatInput"] > div,
.stApp [data-testid="stChatInput"] [data-baseweb="textarea"],
.stApp [data-testid="stChatInput"] [data-baseweb="base-input"] {
  background: transparent !important; border: none !important; box-shadow: none !important;
}
.stApp [data-testid="stChatInput"] textarea {
  color: var(--ink) !important; -webkit-text-fill-color: var(--ink);
  caret-color: var(--orange); font-size: 1.2rem; font-weight: 600;
}
.stApp [data-testid="stChatInput"] textarea::placeholder { color: var(--muted); opacity: 1; font-weight: 500; }
.stApp [data-testid="stChatInput"] button {
  width: 48px; height: 48px; border-radius: 16px;
  background: var(--orange); color: var(--on-orange);
  transition: transform .2s ease, background-color .2s ease, color .2s ease;
}
.stApp [data-testid="stChatInput"] button svg { fill: currentColor; }
.stApp [data-testid="stChatInput"] button:hover:not(:disabled) {
  background: var(--ink); color: var(--bg); transform: translateY(-1px) scale(1.03);
}
.stApp [data-testid="stChatInput"] button:disabled { background: var(--glass2); color: var(--muted); }

/* ---- scrollbars ---- */
.stApp ::-webkit-scrollbar { width: 10px; height: 10px; }
.stApp ::-webkit-scrollbar-track { background: transparent; }
.stApp ::-webkit-scrollbar-thumb {
  background: var(--muted); border-radius: 999px; border: 2px solid transparent; background-clip: content-box;
}

/* ---- motion: gentle, no rotation or tilt ---- */
@keyframes drift-a { from { transform: translate3d(-3%, 2%, 0) scale(1); } to { transform: translate3d(4%, -3%, 0) scale(1.06); } }
@keyframes drift-b { from { transform: translate3d(3%, -2%, 0) scale(1.05); } to { transform: translate3d(-4%, 3%, 0) scale(1); } }
@keyframes rise  { from { transform: translateY(105%); } to { transform: none; } }
@keyframes drop  { from { opacity: 0; transform: translateY(-14px); } to { opacity: 1; transform: none; } }
@keyframes pop   { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: none; } }
@keyframes fade  { from { opacity: 0; } to { opacity: 1; } }
@keyframes sweep { to { background-size: 100% 44%; } }
@keyframes bounce { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-7px); } }
@media (prefers-reduced-motion: reduce) {
  body::before, body::after,
  .stApp *, .stApp *::before, .stApp *::after { animation: none !important; transition: none !important; }
  .hl { background-size: 100% 44%; }
}

/* ---- tablet ---- */
@media (max-width: 1100px) {
  .stApp .block-container { padding: 2.4rem 3.8rem 8.5rem 1.8rem; }
  .stApp [data-testid="stBottomBlockContainer"] { padding: 1rem 3.8rem 1.4rem 1.8rem; }
}

/* ---- small tablets / large phones ---- */
@media (max-width: 900px) {
  .stApp .block-container { padding: 2rem 3.2rem 8.5rem 1.2rem; }
  .stApp [data-testid="stBottomBlockContainer"] { padding: 1rem 3.2rem 1.2rem 1.2rem; }
  .hero-title { font-size: clamp(2.8rem, 13vw, 6rem); }
  .q-bubble { max-width: 92%; }
  .stApp [class*="st-key-answer_"] { max-width: 100%; padding: 1.8rem 1.3rem 1rem; }
}

/* ---- phones ---- */
@media (max-width: 640px) {
  body::before, body::after { inset: -12%; }
  .stApp .block-container { padding: 1.1rem 2.1rem 8.5rem 1rem; }
  .stApp [data-testid="stBottomBlockContainer"] {
    padding: .6rem .75rem calc(.9rem + env(safe-area-inset-bottom, 0px)) .75rem;
  }
  .stApp .stButton > button { font-size: 1rem; padding: .65rem 1rem; border-radius: 14px; box-shadow: 4px 4px 0 var(--shadow); }
  .stApp .stButton > button:hover:not(:disabled) { transform: none; box-shadow: 4px 4px 0 var(--shadow); }

  /* sidebar as a clean sheet on phones */
  .stApp [data-testid="stSidebar"] {
    width: 88vw !important; max-width: 88vw !important;
    -webkit-backdrop-filter: blur(18px); backdrop-filter: blur(18px);
    border-right-width: 2px;
  }
  .stApp [data-testid="stSidebar"] > div:first-child { padding-left: .4rem; padding-right: .4rem; }
  .brand { font-size: 2.6rem; }
  .tagline { font-size: .92rem; margin: .25rem 0 1.1rem; }
  .stApp [data-testid="stFileUploaderDropzone"] { min-height: 140px; border-radius: 18px; padding: 1rem .75rem; }
  .stApp [data-testid="stFileUploaderDropzone"] svg { width: 34px; height: 34px; }
  .stApp [data-testid="stFileUploaderDropzoneInstructions"] span { font-size: 1rem; }

  /* hero */
  .hero { padding: .9rem 0 .5rem; }
  .hero-kicker { font-size: .68rem; letter-spacing: .14em; margin-bottom: .85rem; gap: .55rem; }
  .hero-kicker::before { width: 22px; }
  .hero-title { font-size: clamp(2.55rem, 15vw, 4.6rem); line-height: 1.02; }
  .hero-title .ghost { -webkit-text-stroke-width: 2px; }
  .hero-sub { font-size: 1.12rem; line-height: 1.45; margin-top: 1.25rem; padding-left: .75rem; border-left-width: 2.5px; max-width: 30ch; }

  /* conversation */
  .q-row { margin: 1.5rem 0 1.35rem; }
  .q-bubble {
    max-width: 94%; font-size: clamp(1.25rem, 5.6vw, 1.65rem);
    padding: .75rem 1.05rem .85rem; border-radius: 22px 22px 6px 22px;
    border-width: 2.25px; box-shadow: 5px 5px 0 var(--shadow);
  }
  .stApp [class*="st-key-answer_"] {
    padding: 1.65rem 1.05rem .9rem; margin: 1.1rem 0 1.9rem;
    border-radius: 6px 22px 22px 22px; border-width: 2.25px;
    box-shadow: 5px 5px 0 var(--shadow);
    -webkit-backdrop-filter: none; backdrop-filter: none;
    background: var(--glass2) !important;
  }
  .stApp [class*="st-key-answer_"]::before {
    top: -15px; left: 14px; font-size: .88rem; padding: .1rem .7rem .15rem; border-width: 2px;
  }
  .stApp [class*="st-key-answer_"]::after {
    right: 16px; width: 14px; height: 36px; border-width: 2px; border-top: none;
  }
  .stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] p,
  .stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] li {
    font-size: 1.08rem; line-height: 1.58;
  }
  .stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] {
    overflow-wrap: anywhere;
  }
  .thinking { font-size: .92rem; gap: .35rem; }
  .thinking i { width: 11px; height: 11px; border-width: 1.75px; }

  /* sources */
  .stApp [data-testid="stExpander"] { border-width: 2.25px; border-radius: 14px; margin-top: .45rem; }
  .stApp [data-testid="stExpander"] summary { font-size: .92rem; padding: .35rem .5rem; }
  .chip { font-size: .8rem; padding: .1rem .6rem; border-width: 1.75px; }
  .src { padding-bottom: .75rem; }
  .src p { font-size: .96rem; line-height: 1.45; }

  /* chat bar */
  .stApp [data-testid="stChatInput"] {
    border-radius: 18px; border-width: 2.25px; box-shadow: 4px 5px 0 var(--shadow); padding: .18rem;
  }
  .stApp [data-testid="stChatInput"]:focus-within { box-shadow: 5px 6px 0 var(--line-soft); }
  .stApp [data-testid="stExpandSidebarButton"]::after { content: "Menu"; font-size: .82rem; }
  .stApp [data-testid="stChatInput"] textarea {
    font-size: 1rem !important; line-height: 1.4;
  }
  .stApp [data-testid="stChatInput"] button {
    width: 42px; height: 42px; border-radius: 13px;
  }

  /* compact vertical theme tab */
  .stApp .st-key-theme_btn button {
    padding: .9rem .5rem; gap: .55rem; font-size: .7rem; letter-spacing: .05em;
    border-width: 2px; border-radius: 14px 0 0 14px; box-shadow: -3px 3px 0 var(--shadow);
  }
  .stApp .st-key-theme_btn button::before { width: 12px; height: 12px; border-width: 2px; }
  .stApp .st-key-theme_btn button:hover:not(:disabled) { transform: translateX(-3px); box-shadow: -4px 4px 0 var(--shadow); }

  .stApp [data-testid="stAlert"] { border-width: 2.25px; border-radius: 14px; box-shadow: 3px 3px 0 var(--shadow); }
}

/* ---- very small phones ---- */
@media (max-width: 400px) {
  .stApp .block-container { padding: .85rem 1.85rem 8.5rem .8rem; }
  .stApp [data-testid="stBottomBlockContainer"] { padding-left: .55rem; padding-right: .55rem; }
  .hero-title { font-size: clamp(2.25rem, 14.5vw, 3.4rem); }
  .q-bubble { font-size: 1.18rem; padding: .65rem .9rem .75rem; }
  .stApp [class*="st-key-answer_"] { padding: 1.5rem .85rem .8rem; }
  .stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] p,
  .stApp [class*="st-key-answer_"] [data-testid="stMarkdownContainer"] li { font-size: 1.02rem; }
  .stApp .st-key-theme_btn button { padding: .75rem .42rem; font-size: .64rem; gap: .45rem; }
  .stApp .st-key-theme_btn button::before { width: 10px; height: 10px; }
  .stApp [data-testid="stChatInput"] button { width: 38px; height: 38px; border-radius: 12px; }
  .stApp [data-testid="stChatInput"] textarea { font-size: .96rem !important; }
}

/* ---- touch devices: no sticky hover transforms ---- */
@media (hover: none) {
  .stApp .stButton > button:hover:not(:disabled),
  .stApp [data-testid="stFileUploaderDropzone"]:hover,
  .stApp .st-key-theme_btn button:hover:not(:disabled),
  .stApp [data-testid="stChatInput"] button:hover:not(:disabled) {
    transform: none;
  }
}
"""


def _find_font() -> Path | None:
    here = Path(__file__).resolve()
    for base in (here.parent, *here.parents[:4]):
        for cand in (base / "fonts" / FONT_FILE, base / "app" / "fonts" / FONT_FILE):
            if cand.is_file():
                return cand
    return None


@lru_cache(maxsize=1)
def font_face_css() -> str:
    path = _find_font()
    if path is None:
        return ""
    b64 = base64.b64encode(path.read_bytes()).decode()
    return (
        "@font-face{font-family:'Sterion';"
        f"src:url(data:font/ttf;base64,{b64}) format('truetype');"
        "font-weight:100 900;font-style:normal;font-display:swap;}"
    )


def build_stylesheet(mode: str) -> str:
    tokens = THEMES.get(mode, THEMES["light"])
    root = ":root{" + "".join(f"--{k}:{v};" for k, v in tokens.items()) + "}"
    return f"{FONTS}{font_face_css()}{root}{BASE_CSS}"
