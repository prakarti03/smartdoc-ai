import streamlit as st
import requests

API = "http://localhost:8000"

st.set_page_config(
    page_title="SmartDoc AI",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

/* ── RESET ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #f0f4ff !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: #0a0f2e !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 20% 0%, rgba(56, 132, 255, 0.08) 0%, transparent 60%),
        radial-gradient(ellipse at 80% 100%, rgba(57, 255, 130, 0.06) 0%, transparent 60%),
        #f0f4ff !important;
    min-height: 100vh;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { display: none !important; }
section[data-testid="stMain"] > div { padding-top: 0 !important; }

::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #e8eeff; }
::-webkit-scrollbar-thumb { background: #3884ff; border-radius: 3px; }

/* ── NAVBAR ── */
.navbar {
    background: rgba(255,255,255,0.85);
    backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(56,132,255,0.15);
    padding: 1rem 3rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 100;
}
.nav-brand {
    font-size: 1.5rem;
    font-weight: 800;
    color: #0a0f2e;
    letter-spacing: -0.03em;
}
.nav-brand span {
    color: #3884ff;
}
.nav-brand em {
    font-style: normal;
    color: #39ff82;
}
.nav-pill {
    background: linear-gradient(135deg, #3884ff, #2060dd);
    color: white;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.35rem 1rem;
    border-radius: 20px;
    letter-spacing: 0.05em;
}

/* ── HERO ── */
.hero {
    padding: 4rem 3rem 3rem;
    position: relative;
    overflow: hidden;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    background: rgba(56,132,255,0.1);
    border: 1px solid rgba(56,132,255,0.2);
    border-radius: 20px;
    padding: 0.4rem 1rem;
    font-size: 0.8rem;
    font-weight: 600;
    color: #3884ff;
    letter-spacing: 0.05em;
    margin-bottom: 1.5rem;
}
.hero-dot {
    width: 7px;
    height: 7px;
    background: #39ff82;
    border-radius: 50%;
    display: inline-block;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(0.8); }
}
.hero-title {
    font-size: 3.8rem;
    font-weight: 800;
    color: #0a0f2e;
    line-height: 1.05;
    letter-spacing: -0.04em;
    margin-bottom: 1rem;
}
.hero-title .blue { color: #3884ff; }
.hero-title .green { color: #39ff82; }
.hero-subtitle {
    font-size: 1.15rem;
    color: #4a5578;
    font-weight: 400;
    line-height: 1.6;
    max-width: 600px;
    margin-bottom: 2.5rem;
}
.stats-row {
    display: flex;
    gap: 1.5rem;
    flex-wrap: wrap;
}
.stat-chip {
    background: white;
    border: 1px solid rgba(56,132,255,0.15);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    min-width: 130px;
    box-shadow: 0 2px 12px rgba(56,132,255,0.06);
    transition: all 0.2s;
}
.stat-chip:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(56,132,255,0.12);
}
.stat-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 600;
    color: #3884ff;
    line-height: 1;
}
.stat-label {
    font-size: 0.72rem;
    color: #8892b0;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-top: 0.3rem;
}

/* ── TABS ── */
[data-testid="stTabs"] { background: transparent !important; }
[data-testid="stTabs"] > div:first-child {
    background: white !important;
    border-bottom: 2px solid #e8eeff !important;
    padding: 0 3rem !important;
    gap: 0 !important;
}
button[data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    color: #8892b0 !important;
    background: transparent !important;
    border: none !important;
    border-bottom: 3px solid transparent !important;
    padding: 1.1rem 2rem !important;
    transition: all 0.2s !important;
    letter-spacing: -0.01em !important;
}
button[data-baseweb="tab"]:hover { color: #3884ff !important; }
button[aria-selected="true"][data-baseweb="tab"] {
    color: #3884ff !important;
    border-bottom: 3px solid #3884ff !important;
    background: transparent !important;
}
[data-testid="stTabPanel"] {
    padding: 2.5rem 3rem !important;
    background: transparent !important;
}

/* ── SECTION HEADERS ── */
.section-head {
    font-size: 1.3rem;
    font-weight: 700;
    color: #0a0f2e;
    letter-spacing: -0.02em;
    margin-bottom: 0.4rem;
}
.section-sub {
    font-size: 0.9rem;
    color: #8892b0;
    margin-bottom: 1.5rem;
    font-weight: 400;
}

/* ── CARDS ── */
.card {
    background: white;
    border: 1px solid #e8eeff;
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 2px 16px rgba(56,132,255,0.05);
    transition: all 0.2s;
}
.card:hover {
    box-shadow: 0 6px 24px rgba(56,132,255,0.1);
    border-color: rgba(56,132,255,0.2);
}
.card-accent {
    border-left: 4px solid #3884ff;
}
.card-green {
    border-left: 4px solid #39ff82;
}

/* ── FILE DETECTED ── */
.file-card {
    background: linear-gradient(135deg, #f0f7ff, #e8f3ff);
    border: 1.5px solid rgba(56,132,255,0.2);
    border-radius: 14px;
    padding: 1.4rem 1.8rem;
    margin: 1rem 0;
    display: flex;
    align-items: center;
    gap: 1rem;
}
.file-icon {
    width: 46px;
    height: 46px;
    background: #3884ff;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
    flex-shrink: 0;
}
.file-name {
    font-size: 1.05rem;
    font-weight: 700;
    color: #0a0f2e;
}
.file-size {
    font-size: 0.82rem;
    color: #8892b0;
    margin-top: 2px;
}
.file-badge {
    margin-left: auto;
    background: rgba(57,255,130,0.15);
    border: 1px solid rgba(57,255,130,0.3);
    color: #00a845;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    letter-spacing: 0.06em;
}

/* ── PIPELINE STATUS ── */
.pipeline-card {
    background: white;
    border: 1px solid #e8eeff;
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 2px 12px rgba(56,132,255,0.04);
}
.pipeline-title {
    font-size: 1rem;
    font-weight: 700;
    color: #0a0f2e;
    margin-bottom: 1.2rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.pipeline-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.85rem 1rem;
    background: #f8faff;
    border-radius: 10px;
    margin-bottom: 0.6rem;
    border: 1px solid #eef1ff;
    transition: all 0.2s;
}
.pipeline-item:hover { background: #f0f4ff; }
.pipeline-item-name {
    font-size: 0.9rem;
    font-weight: 600;
    color: #0a0f2e;
}
.pipeline-item-detail {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    color: #8892b0;
    margin-top: 2px;
}
.status-badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    padding: 0.25rem 0.65rem;
    border-radius: 6px;
    letter-spacing: 0.05em;
}
.status-ready {
    background: rgba(57,255,130,0.12);
    color: #00a845;
    border: 1px solid rgba(57,255,130,0.25);
}
.status-idle {
    background: #f0f4ff;
    color: #8892b0;
    border: 1px solid #e8eeff;
}

/* ── BUTTONS ── */
[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #3884ff, #2060dd) !important;
    color: white !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    letter-spacing: -0.01em !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.75rem 2.2rem !important;
    box-shadow: 0 4px 16px rgba(56,132,255,0.3) !important;
    transition: all 0.2s !important;
    cursor: pointer !important;
}
[data-testid="stButton"] > button:hover {
    background: linear-gradient(135deg, #2060dd, #1040bb) !important;
    box-shadow: 0 8px 24px rgba(56,132,255,0.4) !important;
    transform: translateY(-2px) !important;
}

/* ── INPUT ── */
[data-testid="stTextInput"] input {
    background: white !important;
    border: 2px solid #e8eeff !important;
    border-radius: 12px !important;
    color: #0a0f2e !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.9rem 1.2rem !important;
    transition: all 0.2s !important;
    box-shadow: 0 2px 8px rgba(56,132,255,0.04) !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: #3884ff !important;
    box-shadow: 0 0 0 4px rgba(56,132,255,0.1) !important;
}
[data-testid="stTextInput"] label {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    color: #4a5578 !important;
    margin-bottom: 0.4rem !important;
}

/* ── SELECTBOX ── */
[data-testid="stSelectbox"] > div > div {
    background: white !important;
    border: 2px solid #e8eeff !important;
    border-radius: 12px !important;
    color: #0a0f2e !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
}
[data-testid="stSelectbox"] label {
    font-size: 0.88rem !important;
    font-weight: 600 !important;
    color: #4a5578 !important;
}

/* ── ANSWER BOX ── */
.answer-wrapper {
    background: white;
    border: 1px solid #e8eeff;
    border-radius: 16px;
    padding: 2rem;
    margin: 1.5rem 0;
    box-shadow: 0 2px 20px rgba(56,132,255,0.06);
    position: relative;
}
.answer-label {
    position: absolute;
    top: -12px;
    left: 1.5rem;
    background: #3884ff;
    color: white;
    font-size: 0.72rem;
    font-weight: 700;
    padding: 0.25rem 0.8rem;
    border-radius: 6px;
    letter-spacing: 0.08em;
}
.answer-text {
    font-size: 1.05rem;
    line-height: 1.8;
    color: #1a2040;
    font-weight: 400;
}

/* ── META BAR ── */
.meta-bar {
    display: flex;
    gap: 0;
    background: #f8faff;
    border: 1px solid #e8eeff;
    border-radius: 12px;
    overflow: hidden;
    margin-top: 1rem;
}
.meta-item {
    flex: 1;
    padding: 0.9rem 1.2rem;
    border-right: 1px solid #e8eeff;
    text-align: center;
}
.meta-item:last-child { border-right: none; }
.meta-val {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1rem;
    font-weight: 600;
    color: #3884ff;
    display: block;
}
.meta-key {
    font-size: 0.7rem;
    font-weight: 600;
    color: #8892b0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 2px;
    display: block;
}

/* ── SCORE CARDS ── */
.scores-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin: 1.5rem 0;
}
.score-card {
    background: white;
    border: 1px solid #e8eeff;
    border-radius: 14px;
    padding: 1.4rem;
    text-align: center;
    box-shadow: 0 2px 12px rgba(56,132,255,0.04);
    transition: all 0.2s;
    position: relative;
    overflow: hidden;
}
.score-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #3884ff, #39ff82);
}
.score-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 24px rgba(56,132,255,0.12);
}
.score-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2.5rem;
    font-weight: 600;
    color: #3884ff;
    line-height: 1;
    display: block;
}
.score-name {
    font-size: 0.78rem;
    font-weight: 700;
    color: #8892b0;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 0.5rem;
    display: block;
}

/* ── JUDGE REASON ── */
.reason-box {
    background: linear-gradient(135deg, #f0f7ff, #f8fffc);
    border: 1px solid rgba(56,132,255,0.15);
    border-left: 3px solid #39ff82;
    border-radius: 10px;
    padding: 1rem 1.4rem;
    margin-top: 0.8rem;
    font-size: 0.9rem;
    color: #4a5578;
    line-height: 1.6;
    font-style: italic;
}

/* ── CHUNK EXPANDER ── */
[data-testid="stExpander"] {
    background: white !important;
    border: 1px solid #e8eeff !important;
    border-radius: 12px !important;
    margin-bottom: 0.7rem !important;
    box-shadow: 0 2px 8px rgba(56,132,255,0.03) !important;
    overflow: hidden !important;
}
[data-testid="stExpander"] summary {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    color: #4a5578 !important;
    padding: 1rem 1.4rem !important;
}
[data-testid="stExpander"] summary:hover { color: #3884ff !important; }

/* ── ALERTS ── */
[data-testid="stAlert"] {
    border-radius: 12px !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-size: 0.95rem !important;
}

/* ── SPINNER ── */
[data-testid="stSpinner"] { color: #3884ff !important; }

/* ── EMPTY STATE ── */
.empty-state {
    text-align: center;
    padding: 5rem 2rem;
}
.empty-icon {
    font-size: 3.5rem;
    margin-bottom: 1rem;
    display: block;
}
.empty-title {
    font-size: 1.4rem;
    font-weight: 700;
    color: #0a0f2e;
    margin-bottom: 0.5rem;
}
.empty-sub {
    font-size: 1rem;
    color: #8892b0;
    font-weight: 400;
}

/* ── EVAL SUMMARY ── */
.eval-summary {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 2rem;
}
.eval-card {
    background: white;
    border: 1px solid #e8eeff;
    border-radius: 14px;
    padding: 1.4rem 1.2rem;
    text-align: center;
    box-shadow: 0 2px 12px rgba(56,132,255,0.04);
    transition: all 0.2s;
}
.eval-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(56,132,255,0.1);
    border-color: rgba(56,132,255,0.2);
}
.eval-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 2rem;
    font-weight: 700;
    color: #3884ff;
    line-height: 1;
    display: block;
}
.eval-label {
    font-size: 0.72rem;
    font-weight: 700;
    color: #8892b0;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 0.4rem;
    display: block;
}

/* ── QUERY LOG ENTRY ── */
.query-badge {
    display: inline-block;
    background: #3884ff;
    color: white;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    margin-right: 0.5rem;
}

/* ── FILE UPLOADER ── */
[data-testid="stFileUploader"] {
    background: white !important;
    border: 2px dashed rgba(56,132,255,0.25) !important;
    border-radius: 14px !important;
    padding: 1.5rem !important;
    transition: all 0.2s !important;
}
[data-testid="stFileUploader"]:hover {
    border-color: #3884ff !important;
    background: #f0f7ff !important;
}

@media (max-width: 768px) {
    .hero-title { font-size: 2.4rem; }
    .stats-row { gap: 1rem; }
    .scores-grid { grid-template-columns: 1fr; }
    .eval-summary { grid-template-columns: repeat(2, 1fr); }
    .meta-bar { flex-direction: column; }
    .hero { padding: 2rem 1.5rem; }
    [data-testid="stTabPanel"] { padding: 1.5rem !important; }
}
</style>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "chunks_count" not in st.session_state:
    st.session_state.chunks_count = 0
if "doc_name" not in st.session_state:
    st.session_state.doc_name = "None"
if "history" not in st.session_state:
    st.session_state.history = []

# ── Navbar ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="navbar">
    <div class="nav-brand">Smart<span>Doc</span> <em>AI</em></div>
    <div class="nav-pill">◈ RAG SYSTEM v1.0</div>
</div>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
doc_display = st.session_state.doc_name[:18] + "…" if len(st.session_state.doc_name) > 18 else st.session_state.doc_name

st.markdown(f"""
<div class="hero">
    <div class="hero-eyebrow">
        <span class="hero-dot"></span>
        Retrieval Augmented Generation · Powered by Llama 3.3 · Groq Cloud
    </div>
    <div class="hero-title">
        Intelligent<br>Document <span class="blue">Q&A</span> <span class="green">System</span>
    </div>
    <div class="hero-subtitle">
        Upload any PDF, ask questions in natural language, and get accurate AI-powered answers
        grounded strictly in your document — with full source transparency and automated evaluation.
    </div>
    <div class="stats-row">
        <div class="stat-chip">
            <div class="stat-num">{st.session_state.chunks_count}</div>
            <div class="stat-label">Chunks Indexed</div>
        </div>
        <div class="stat-chip">
            <div class="stat-num">{len(st.session_state.history)}</div>
            <div class="stat-label">Queries Run</div>
        </div>
        <div class="stat-chip">
            <div class="stat-num" style="font-size:1.1rem">{doc_display}</div>
            <div class="stat-label">Active Document</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📄  Upload Document", "💬  Query", "📊  Evaluation Dashboard"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 — UPLOAD
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    col1, col2 = st.columns([3, 2], gap="large")

    with col1:
        st.markdown('<div class="section-head">Upload Your Document</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Supported format: PDF · Max recommended size: 50MB</div>', unsafe_allow_html=True)

        f = st.file_uploader("Drop your PDF here or click to browse", type=["pdf"], label_visibility="collapsed")

        if f:
            st.markdown(f"""
            <div class="file-card">
                <div class="file-icon">📄</div>
                <div>
                    <div class="file-name">{f.name}</div>
                    <div class="file-size">{round(f.size/1024, 1)} KB · PDF Document</div>
                </div>
                <div class="file-badge">READY TO INGEST</div>
            </div>
            """, unsafe_allow_html=True)

            if st.button("◈  Ingest Document", use_container_width=False):
                with st.spinner("Parsing PDF · Chunking text · Generating embeddings · Storing vectors..."):
                    try:
                        r = requests.post(f"{API}/ingest", files={"file": f})
                        data = r.json()
                        st.session_state["collection"] = data["collection"]
                        st.session_state.chunks_count = data["chunks"]
                        st.session_state.doc_name = f.name
                        st.success(f"✅ Successfully indexed **{data['chunks']} chunks** from **{f.name}**. Head to the Query tab to start asking questions.")
                        st.rerun()
                    except Exception as e:
                        st.error(f"⚠️ Backend unreachable — make sure uvicorn is running on port 8000.\n\n`{e}`")
        else:
            st.markdown("""
            <div style="text-align:center;padding:3rem 2rem;background:white;border:2px dashed rgba(56,132,255,0.2);border-radius:14px;margin-top:1rem;">
                <div style="font-size:2.5rem;margin-bottom:0.8rem;">📂</div>
                <div style="font-size:1rem;font-weight:600;color:#4a5578;margin-bottom:0.3rem;">No file selected yet</div>
                <div style="font-size:0.85rem;color:#8892b0;">Use the uploader above to select your PDF</div>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        active = st.session_state.chunks_count > 0
        status_class = "status-ready" if active else "status-idle"
        status_text = "ACTIVE" if active else "IDLE"

        steps = [
            ("PDF Parser", "PyPDF2", "Extracts raw text from pages"),
            ("Chunker", "400w / 80 overlap", "Splits text into pieces"),
            ("Embedder", "MiniLM-L6-v2", "Converts text to vectors"),
            ("Vector Store", "ChromaDB", "Saves embeddings to disk"),
        ]

        st.markdown('<div class="pipeline-card">', unsafe_allow_html=True)
        st.markdown('<div class="pipeline-title">⚙️ Pipeline Components</div>', unsafe_allow_html=True)

        for name, detail, desc in steps:
            st.markdown(f"""
            <div class="pipeline-item">
                <div>
                    <div class="pipeline-item-name">{name}</div>
                    <div class="pipeline-item-detail">{detail} · {desc}</div>
                </div>
                <div class="status-badge {status_class}">{status_text}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        if active:
            st.markdown(f"""
            <div style="background:linear-gradient(135deg,#f0fff6,#e8fff2);border:1.5px solid rgba(57,255,130,0.3);
                        border-radius:14px;padding:1.2rem 1.5rem;margin-top:1rem;text-align:center;">
                <div style="font-size:1.8rem;font-weight:700;color:#00a845;font-family:'JetBrains Mono',monospace">{st.session_state.chunks_count}</div>
                <div style="font-size:0.78rem;font-weight:700;color:#00a845;text-transform:uppercase;letter-spacing:0.1em;margin-top:0.2rem">Chunks Stored in ChromaDB</div>
                <div style="font-size:0.82rem;color:#4a5578;margin-top:0.5rem">{st.session_state.doc_name}</div>
            </div>
            """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 — QUERY
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    if "collection" not in st.session_state:
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">📋</span>
            <div class="empty-title">No Document Loaded</div>
            <div class="empty-sub">Please upload and ingest a PDF in the Upload tab first before running queries.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown('<div class="section-head">Ask a Question</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="section-sub">Querying: <strong>{st.session_state.doc_name}</strong> · {st.session_state.chunks_count} chunks available</div>', unsafe_allow_html=True)

        qcol1, qcol2 = st.columns([4, 1], gap="medium")
        with qcol1:
            question = st.text_input("Your Question", placeholder="e.g. What are the main topics covered in this document?")
        with qcol2:
            prompt_type = st.selectbox("Prompt Mode", ["cot", "zero_shot", "few_shot"])

        if st.button("◈  Run Query", use_container_width=False) and question:
            with st.spinner("Retrieving relevant chunks · Ranking · Generating answer · Evaluating..."):
                try:
                    r = requests.post(f"{API}/query", json={
                        "question": question,
                        "collection": st.session_state["collection"],
                        "provider": "groq",
                        "prompt_type": prompt_type
                    })
                    data = r.json()
                    st.session_state.history.append({
                        "q": question,
                        "a": data["answer"],
                        "scores": data.get("scores", {}),
                        "meta": data.get("meta", {}),
                        "prompt": prompt_type
                    })

                    # Answer
                    st.markdown('<div class="section-head" style="margin-top:2rem">Generated Answer</div>', unsafe_allow_html=True)
                    if data.get("flagged"):
                        st.warning("⚠️ This response was flagged by the guardrails safety layer.")

                    st.markdown(f"""
                    <div class="answer-wrapper">
                        <div class="answer-label">AI RESPONSE</div>
                        <div class="answer-text">{data["answer"]}</div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Meta bar
                    meta = data.get("meta", {})
                    st.markdown(f"""
                    <div class="meta-bar">
                        <div class="meta-item">
                            <span class="meta-val">{meta.get('provider','GROQ').upper()}</span>
                            <span class="meta-key">Model Provider</span>
                        </div>
                        <div class="meta-item">
                            <span class="meta-val">{meta.get('tokens','—')}</span>
                            <span class="meta-key">Tokens Used</span>
                        </div>
                        <div class="meta-item">
                            <span class="meta-val">{meta.get('latency','—')}s</span>
                            <span class="meta-key">Latency</span>
                        </div>
                        <div class="meta-item">
                            <span class="meta-val">{prompt_type.replace('_',' ').upper()}</span>
                            <span class="meta-key">Prompt Mode</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

                    # Scores
                    scores = data.get("scores", {})
                    if scores:
                        st.markdown('<div class="section-head" style="margin-top:2rem">Evaluation Scores</div>', unsafe_allow_html=True)
                        faith = scores.get("faithfulness", "—")
                        rel   = scores.get("relevance", "—")
                        rouge = scores.get("rouge_l", "N/A")
                        reason = scores.get("reason", "")

                        st.markdown(f"""
                        <div class="scores-grid">
                            <div class="score-card">
                                <span class="score-num">{faith}</span>
                                <span class="score-name">Faithfulness</span>
                            </div>
                            <div class="score-card">
                                <span class="score-num">{rel}</span>
                                <span class="score-name">Relevance</span>
                            </div>
                            <div class="score-card">
                                <span class="score-num">{rouge}</span>
                                <span class="score-name">ROUGE-L</span>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        if reason:
                            st.markdown(f'<div class="reason-box">💬 {reason}</div>', unsafe_allow_html=True)

                    # Source chunks
                    st.markdown('<div class="section-head" style="margin-top:2rem">Retrieved Source Chunks</div>', unsafe_allow_html=True)
                    st.markdown('<div class="section-sub">These are the exact paragraphs from your document used to generate the answer</div>', unsafe_allow_html=True)

                    for i, chunk in enumerate(data.get("chunks", [])):
                        with st.expander(f"Chunk {i+1:02d} — click to expand"):
                            st.markdown(f"""
                            <div style="font-size:0.95rem;line-height:1.8;color:#4a5578;padding:0.5rem 0">{chunk}</div>
                            """, unsafe_allow_html=True)

                except Exception as e:
                    st.error(f"⚠️ Query failed — {e}")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 — EVALUATION DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-head">Evaluation Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Aggregate metrics and query history across your session</div>', unsafe_allow_html=True)

    if not st.session_state.history:
        st.markdown("""
        <div class="empty-state">
            <span class="empty-icon">📊</span>
            <div class="empty-title">No Data Yet</div>
            <div class="empty-sub">Run queries in the Query tab to populate this dashboard with evaluation metrics.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        faith_vals = [h["scores"].get("faithfulness") for h in st.session_state.history if isinstance(h["scores"].get("faithfulness"), (int, float))]
        rel_vals   = [h["scores"].get("relevance")    for h in st.session_state.history if isinstance(h["scores"].get("relevance"),    (int, float))]
        lat_vals   = [h["meta"].get("latency", 0)     for h in st.session_state.history]
        tok_vals   = [h["meta"].get("tokens", 0)      for h in st.session_state.history]

        avg_faith = round(sum(faith_vals)/len(faith_vals), 2) if faith_vals else "—"
        avg_rel   = round(sum(rel_vals)/len(rel_vals), 2)     if rel_vals   else "—"
        avg_lat   = round(sum(lat_vals)/len(lat_vals), 2)     if lat_vals   else "—"
        total_tok = sum(tok_vals)

        st.markdown(f"""
        <div class="eval-summary">
            <div class="eval-card">
                <span class="eval-num">{len(st.session_state.history)}</span>
                <span class="eval-label">Total Queries</span>
            </div>
            <div class="eval-card">
                <span class="eval-num">{avg_faith}</span>
                <span class="eval-label">Avg Faithfulness</span>
            </div>
            <div class="eval-card">
                <span class="eval-num">{avg_rel}</span>
                <span class="eval-label">Avg Relevance</span>
            </div>
            <div class="eval-card">
                <span class="eval-num">{avg_lat}s</span>
                <span class="eval-label">Avg Latency</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-head">Query History</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-sub">Most recent queries shown first</div>', unsafe_allow_html=True)

        for i, entry in enumerate(reversed(st.session_state.history)):
            idx = len(st.session_state.history) - i
            faith = entry["scores"].get("faithfulness", "—")
            rel   = entry["scores"].get("relevance", "—")
            lat   = entry["meta"].get("latency", "—")
            tok   = entry["meta"].get("tokens", "—")
            prompt = entry.get("prompt", "cot").replace("_", " ").upper()

            with st.expander(f"Q{idx:02d} — {entry['q'][:80]}"):
                st.markdown(f"""
                <div class="answer-wrapper" style="margin-top:0.5rem">
                    <div class="answer-label">ANSWER</div>
                    <div class="answer-text">{entry["a"]}</div>
                </div>
                <div class="meta-bar" style="margin-top:1rem">
                    <div class="meta-item">
                        <span class="meta-val">{faith}</span>
                        <span class="meta-key">Faithfulness</span>
                    </div>
                    <div class="meta-item">
                        <span class="meta-val">{rel}</span>
                        <span class="meta-key">Relevance</span>
                    </div>
                    <div class="meta-item">
                        <span class="meta-val">{lat}s</span>
                        <span class="meta-key">Latency</span>
                    </div>
                    <div class="meta-item">
                        <span class="meta-val">{tok}</span>
                        <span class="meta-key">Tokens</span>
                    </div>
                    <div class="meta-item">
                        <span class="meta-val" style="font-size:0.85rem">{prompt}</span>
                        <span class="meta-key">Prompt Mode</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)