"""
Streamlit frontend for AI-powered Content Summarizer.
Runs directly against Groq using the API key from .env.
"""

import html
import os
from typing import Optional

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(
    page_title="AI Content Summarizer",
    page_icon="S",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

  :root {
    --bg: #f6f2eb;
    --ink: #1e2528;
    --muted: #6b7477;
    --panel: rgba(255, 252, 247, 0.86);
    --panel-strong: #fffcf7;
    --line: rgba(30, 37, 40, 0.12);
    --teal: #0f766e;
    --teal-deep: #0b4f4a;
    --coral: #e85d4f;
    --gold: #d8a31f;
    --blue: #315f9f;
    --shadow: 0 24px 70px rgba(31, 38, 40, 0.13);
  }

  html, body, [class*="css"] {
    font-family: "Inter", sans-serif;
    color: var(--ink);
  }

  .stApp {
    background:
      radial-gradient(circle at top left, rgba(15, 118, 110, 0.18), transparent 31rem),
      radial-gradient(circle at 85% 12%, rgba(232, 93, 79, 0.14), transparent 28rem),
      linear-gradient(135deg, #f6f2eb 0%, #edf5f1 52%, #f9efe7 100%);
  }

  .block-container {
    max-width: 1220px;
    padding: 1.4rem 2rem 4rem !important;
  }

  #MainMenu, footer, header {
    visibility: hidden;
  }

  [data-testid="stSidebar"] {
    background: rgba(255, 252, 247, 0.88) !important;
    border-right: 1px solid var(--line);
    box-shadow: 18px 0 60px rgba(30, 37, 40, 0.08);
    backdrop-filter: blur(18px);
  }

  [data-testid="stSidebar"] .block-container {
    padding: 1.7rem 1.25rem 2rem !important;
  }

  .sidebar-brand {
    display: grid;
    gap: 0.55rem;
    padding: 0.4rem 0 1.35rem;
  }

  .brand-mark {
    width: 42px;
    height: 42px;
    border-radius: 8px;
    display: grid;
    place-items: center;
    background: #1e2528;
    color: #fffcf7;
    font-family: "Space Grotesk", sans-serif;
    font-weight: 700;
    box-shadow: 0 12px 30px rgba(30, 37, 40, 0.18);
  }

  .brand-title {
    font-family: "Space Grotesk", sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    letter-spacing: 0;
  }

  .brand-subtitle {
    color: var(--muted);
    font-size: 0.82rem;
    line-height: 1.45;
  }

  .sidebar-label {
    color: #445054;
    display: block;
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.11em;
    margin: 1.05rem 0 0.42rem;
    text-transform: uppercase;
  }

  .sidebar-note {
    border-top: 1px solid var(--line);
    color: var(--muted);
    font-size: 0.78rem;
    line-height: 1.55;
    margin-top: 1.35rem;
    padding-top: 1rem;
  }

  .hero {
    align-items: end;
    display: grid;
    gap: 1.25rem;
    grid-template-columns: minmax(0, 1fr) auto;
    margin: 1rem 0 1.2rem;
  }

  .eyebrow {
    align-items: center;
    color: var(--teal-deep);
    display: inline-flex;
    font-size: 0.76rem;
    font-weight: 800;
    gap: 0.45rem;
    letter-spacing: 0.12em;
    margin-bottom: 0.75rem;
    text-transform: uppercase;
  }

  .eyebrow::before {
    background: var(--coral);
    border-radius: 999px;
    content: "";
    height: 8px;
    width: 8px;
  }

  .hero-title {
    color: var(--ink);
    font-family: "Space Grotesk", sans-serif;
    font-size: clamp(2.35rem, 6vw, 5.8rem);
    font-weight: 700;
    letter-spacing: 0;
    line-height: 0.94;
    margin: 0;
    max-width: 920px;
  }

  .hero-title span {
    color: var(--teal);
  }

  .hero-copy {
    color: var(--muted);
    font-size: clamp(0.96rem, 1.8vw, 1.12rem);
    line-height: 1.65;
    margin: 1rem 0 0;
    max-width: 680px;
  }

  .hero-meter {
    background: rgba(255, 252, 247, 0.72);
    border: 1px solid var(--line);
    border-radius: 8px;
    box-shadow: var(--shadow);
    min-width: 220px;
    padding: 1rem;
  }

  .meter-label {
    color: var(--muted);
    font-size: 0.72rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
  }

  .meter-value {
    color: var(--ink);
    font-family: "Space Grotesk", sans-serif;
    font-size: 2rem;
    font-weight: 700;
    margin-top: 0.3rem;
  }

  .meter-bar {
    background: rgba(30, 37, 40, 0.09);
    border-radius: 999px;
    height: 8px;
    margin-top: 0.75rem;
    overflow: hidden;
  }

  .meter-bar span {
    animation: barIn 0.85s ease both;
    background: linear-gradient(90deg, var(--teal), var(--gold), var(--coral));
    display: block;
    height: 100%;
    width: 68%;
  }

  @keyframes barIn {
    from { transform: translateX(-100%); }
    to { transform: translateX(0); }
  }

  .studio-panel {
    background: var(--panel);
    border: 1px solid var(--line);
    border-radius: 8px;
    box-shadow: var(--shadow);
    padding: 1rem;
  }

  .section-kicker {
    color: var(--teal-deep);
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    margin-bottom: 0.75rem;
    text-transform: uppercase;
  }

  .meta-line {
    color: var(--muted);
    font-size: 0.82rem;
    margin: 0.65rem 0 0;
    text-align: right;
  }

  .stats-row {
    display: grid;
    gap: 0.75rem;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    margin: 1.2rem 0 1rem;
  }

  .stat-box {
    background: rgba(255, 252, 247, 0.78);
    border: 1px solid var(--line);
    border-radius: 8px;
    box-shadow: 0 14px 38px rgba(30, 37, 40, 0.08);
    overflow: hidden;
    padding: 1rem;
    position: relative;
  }

  .stat-box::before {
    content: "";
    inset: 0 0 auto 0;
    height: 4px;
    position: absolute;
  }

  .stat-box:nth-child(1)::before { background: var(--teal); }
  .stat-box:nth-child(2)::before { background: var(--blue); }
  .stat-box:nth-child(3)::before { background: var(--coral); }

  .stat-value {
    font-family: "Space Grotesk", sans-serif;
    font-size: clamp(1.55rem, 3vw, 2.15rem);
    font-weight: 700;
  }

  .stat-label {
    color: var(--muted);
    font-size: 0.74rem;
    font-weight: 800;
    letter-spacing: 0.09em;
    margin-top: 0.15rem;
    text-transform: uppercase;
  }

  .result-grid {
    display: grid;
    gap: 1rem;
    grid-template-columns: minmax(0, 1.45fr) minmax(280px, 0.8fr);
  }

  .result-card {
    background: var(--panel-strong);
    border: 1px solid var(--line);
    border-radius: 8px;
    box-shadow: var(--shadow);
    padding: 1.2rem;
  }

  .result-title {
    align-items: center;
    color: var(--ink);
    display: flex;
    font-family: "Space Grotesk", sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    gap: 0.55rem;
    margin-bottom: 0.9rem;
  }

  .title-chip {
    background: var(--gold);
    border-radius: 999px;
    display: inline-block;
    height: 0.55rem;
    width: 0.55rem;
  }

  .summary-box {
    background:
      linear-gradient(90deg, rgba(15, 118, 110, 0.09), transparent 38%),
      #f8f4ed;
    border: 1px solid rgba(15, 118, 110, 0.16);
    border-radius: 8px;
    color: #273033;
    font-size: 1rem;
    line-height: 1.78;
    padding: 1.05rem 1.1rem;
  }

  .kp-item {
    border-bottom: 1px solid var(--line);
    color: #344044;
    display: grid;
    font-size: 0.92rem;
    gap: 0.65rem;
    grid-template-columns: 1.5rem 1fr;
    line-height: 1.55;
    padding: 0.78rem 0;
  }

  .kp-item:last-child {
    border-bottom: 0;
  }

  .kp-num {
    align-items: center;
    background: #e8f4ef;
    border: 1px solid rgba(15, 118, 110, 0.18);
    border-radius: 999px;
    color: var(--teal-deep);
    display: inline-flex;
    font-size: 0.72rem;
    font-weight: 800;
    height: 1.5rem;
    justify-content: center;
    width: 1.5rem;
  }

  .adjust-note {
    background: #f4efe5;
    border: 1px solid rgba(216, 163, 31, 0.28);
    border-radius: 8px;
    color: #655b47;
    font-size: 0.84rem;
    line-height: 1.55;
    margin-top: 1rem;
    padding: 0.95rem;
  }

  .stTabs [data-baseweb="tab-list"] {
    gap: 0.35rem;
  }

  .stTabs [data-baseweb="tab"] {
    background: rgba(255, 252, 247, 0.65);
    border: 1px solid var(--line);
    border-radius: 8px;
    color: var(--muted);
    font-weight: 700;
    height: 2.65rem;
    padding: 0 1.05rem;
    transition: all 180ms ease;
  }

  .stTabs [aria-selected="true"] {
    background: #1e2528;
    color: #fffcf7;
  }

  .stTextArea textarea,
  .stTextInput input,
  .stSelectbox > div > div {
    background: rgba(255, 252, 247, 0.9) !important;
    border: 1px solid var(--line) !important;
    border-radius: 8px !important;
    box-shadow: none !important;
    color: var(--ink) !important;
    font-family: "Inter", sans-serif !important;
    transition: border-color 180ms ease, box-shadow 180ms ease, transform 180ms ease !important;
  }

  .stTextArea textarea:focus,
  .stTextInput input:focus {
    border-color: rgba(15, 118, 110, 0.65) !important;
    box-shadow: 0 0 0 4px rgba(15, 118, 110, 0.12) !important;
  }

  [data-testid="stFileUploadDropzone"] {
    background: rgba(255, 252, 247, 0.74) !important;
    border: 1px dashed rgba(15, 118, 110, 0.42) !important;
    border-radius: 8px !important;
    transition: border-color 180ms ease, background 180ms ease, transform 180ms ease;
  }

  [data-testid="stFileUploadDropzone"]:hover {
    background: #fffcf7 !important;
    border-color: var(--coral) !important;
    transform: translateY(-1px);
  }

  .stButton > button {
    background: #1e2528 !important;
    border: 1px solid #1e2528 !important;
    border-radius: 8px !important;
    box-shadow: 0 16px 32px rgba(30, 37, 40, 0.2) !important;
    color: #fffcf7 !important;
    font-family: "Space Grotesk", sans-serif !important;
    font-size: 0.98rem !important;
    font-weight: 700 !important;
    letter-spacing: 0 !important;
    padding: 0.7rem 1rem !important;
    transition: transform 180ms ease, box-shadow 180ms ease, background 180ms ease !important;
  }

  .stButton > button:hover {
    background: var(--teal-deep) !important;
    box-shadow: 0 18px 38px rgba(15, 118, 110, 0.24) !important;
    transform: translateY(-2px);
  }

  .stButton > button:active {
    transform: translateY(0);
  }

  .stAlert {
    border-radius: 8px;
  }

  @media (max-width: 900px) {
    .block-container {
      padding: 1rem 1rem 3rem !important;
    }

    .hero,
    .result-grid {
      grid-template-columns: 1fr;
    }

    .hero-meter {
      min-width: 0;
    }

    .stats-row {
      grid-template-columns: 1fr;
    }
  }
</style>
""",
    unsafe_allow_html=True,
)


def call_groq(content: str, length: str, style: str, focus: Optional[str]) -> dict:
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    length_map = {
        "Short (~80 words)": "Keep it under 80 words.",
        "Medium (150-250 words)": "Aim for 150-250 words.",
        "Detailed (300-500 words)": "Aim for 300-500 words.",
    }
    style_map = {
        "Paragraph prose": "Write in clear, flowing prose paragraphs.",
        "Bullet points": "Use concise bullet points for every idea.",
        "TL;DR": "Start with a one-sentence TL;DR, then 2-3 supporting sentences.",
    }

    focus_hint = f"\nPay special attention to: {focus}" if focus else ""
    prompt = f"""You are an expert content analyst. Summarize the following content.

Instructions:
- {length_map.get(length, "Aim for 150-250 words.")}
- {style_map.get(style, "Write in clear, flowing prose paragraphs.")}{focus_hint}

After the summary, output exactly this block (no extra text outside it):
KEY_POINTS_START
- <point 1>
- <point 2>
- <point 3>
KEY_POINTS_END

Content to summarize:
\"\"\"
{content}
\"\"\"
"""

    message = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = message.choices[0].message.content.strip()

    if "KEY_POINTS_START" in raw and "KEY_POINTS_END" in raw:
        summary = raw[: raw.index("KEY_POINTS_START")].strip()
        kp_block = raw[
            raw.index("KEY_POINTS_START")
            + len("KEY_POINTS_START") : raw.index("KEY_POINTS_END")
        ].strip()
        key_points = [line.lstrip("-* ").strip() for line in kp_block.splitlines() if line.strip()]
    else:
        summary = raw
        key_points = []

    orig_words = len(content.split())
    summ_words = len(summary.split())
    compression = round((1 - summ_words / max(orig_words, 1)) * 100, 1)

    return {
        "summary": summary,
        "key_points": key_points,
        "word_count_original": orig_words,
        "word_count_summary": summ_words,
        "compression_ratio": compression,
    }


with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
          <div class="brand-mark">S</div>
          <div>
            <div class="brand-title">Summary Studio</div>
            <div class="brand-subtitle">Shape long content into crisp, usable notes.</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<span class="sidebar-label">Summary length</span>', unsafe_allow_html=True)
    summary_length = st.selectbox(
        "Length",
        ["Short (~80 words)", "Medium (150-250 words)", "Detailed (300-500 words)"],
        index=1,
        label_visibility="collapsed",
    )

    st.markdown('<span class="sidebar-label">Output style</span>', unsafe_allow_html=True)
    summary_style = st.selectbox(
        "Style",
        ["Paragraph prose", "Bullet points", "TL;DR"],
        label_visibility="collapsed",
    )

    st.markdown('<span class="sidebar-label">Focus area</span>', unsafe_allow_html=True)
    focus_area = st.text_input(
        "Focus",
        placeholder="risks, dates, decisions, technical points",
        label_visibility="collapsed",
    )

    st.markdown(
        """
        <div class="sidebar-note">
          Paste text or upload a plain-text file. The model returns a summary,
          three key points, and compression stats.
        </div>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    """
    <section class="hero">
      <div>
        <div class="eyebrow">AI summarizer</div>
        <h1 class="hero-title">Turn dense text into <span>decision-ready</span> notes.</h1>
        <p class="hero-copy">
          A calmer workspace for articles, reports, meeting notes, and research.
          Tune the length, choose the voice, and get the important parts without the drag.
        </p>
      </div>
      <aside class="hero-meter">
        <div class="meter-label">Typical compression</div>
        <div class="meter-value">60-85%</div>
        <div class="meter-bar"><span></span></div>
      </aside>
    </section>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="studio-panel">', unsafe_allow_html=True)
st.markdown('<div class="section-kicker">Source material</div>', unsafe_allow_html=True)
tab_text, tab_file = st.tabs(["Paste text", "Upload file"])

user_content = ""

with tab_text:
    user_content_text = st.text_area(
        "Content",
        placeholder="Paste an article, report, email thread, meeting transcript, research note...",
        height=290,
        label_visibility="collapsed",
    )
    if user_content_text:
        user_content = user_content_text

with tab_file:
    uploaded = st.file_uploader(
        "Upload a .txt or .md file",
        type=["txt", "md"],
        label_visibility="collapsed",
    )
    if uploaded:
        user_content = uploaded.read().decode("utf-8", errors="replace")
        st.success(f"Loaded {uploaded.name} - {len(user_content.split()):,} words detected.")

if user_content:
    wc = len(user_content.split())
    st.markdown(
        f'<p class="meta-line">{wc:,} words / {len(user_content):,} characters</p>',
        unsafe_allow_html=True,
    )

button_col, spacer_col = st.columns([1, 2.8])
with button_col:
    run = st.button("Summarize", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

if run:
    if not user_content or len(user_content.strip()) < 50:
        st.error("Please provide at least 50 characters of content to summarize.")
    else:
        with st.spinner("Reading, ranking, and compressing..."):
            try:
                result = call_groq(
                    content=user_content,
                    length=summary_length,
                    style=summary_style,
                    focus=focus_area or None,
                )
                st.session_state["result"] = result
            except Exception as exc:
                st.error(f"Error: {exc}")

if "result" in st.session_state:
    r = st.session_state["result"]
    summary_html = html.escape(r["summary"]).replace("\n", "<br>")

    st.markdown(
        f"""
        <div class="stats-row">
          <div class="stat-box">
            <div class="stat-value">{r["word_count_original"]:,}</div>
            <div class="stat-label">Original words</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">{r["word_count_summary"]:,}</div>
            <div class="stat-label">Summary words</div>
          </div>
          <div class="stat-box">
            <div class="stat-value">{r["compression_ratio"]}%</div>
            <div class="stat-label">Compressed</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    key_points_html = ""
    if r["key_points"]:
        key_points_html = "".join(
            f"""
            <div class="kp-item">
              <span class="kp-num">{index}</span>
              <span>{html.escape(point)}</span>
            </div>
            """
            for index, point in enumerate(r["key_points"], start=1)
        )
    else:
        key_points_html = '<div class="kp-item"><span class="kp-num">1</span><span>No key points were returned.</span></div>'

    st.markdown(
        f"""
        <div class="result-grid">
          <section class="result-card">
            <div class="result-title"><span class="title-chip"></span>Summary</div>
            <div class="summary-box">{summary_html}</div>
          </section>
          <aside class="result-card">
            <div class="result-title"><span class="title-chip"></span>Key points</div>
            {key_points_html}
            <div class="adjust-note">
              Change length, style, or focus in the sidebar and run it again for another version.
            </div>
          </aside>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("Show plain text summary"):
        st.code(r["summary"])
