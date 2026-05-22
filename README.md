# ✦ AI Content Summarizer

A clean, production-ready content summarizer built with **Streamlit** + **Claude (Anthropic)**.  
Paste any text — articles, reports, meeting notes, research papers — and get a sharp summary instantly.

---

## Features

| Feature | Detail |
|---|---|
| **Adjustable length** | Short / Medium / Detailed |
| **Output styles** | Paragraph prose · Bullet points · TL;DR |
| **Custom focus** | Guide Claude to prioritise specific aspects |
| **File upload** | `.txt` and `.md` files supported |
| **Key points** | Auto-extracted alongside the summary |
| **Stats** | Original words, summary words, compression ratio |
| **FastAPI backend** | Optional separate API server (`backend.py`) |

---

## Project Structure

```
ai-summarizer/
├── app.py               ← Streamlit app (main entry point)
├── backend.py           ← FastAPI REST API (optional, standalone)
├── requirements.txt
├── .gitignore
└── .streamlit/
    ├── config.toml      ← Theme & server settings
    └── secrets.toml     ← 🔒 API key (never commit this)
```

---

## Quick Start (local)

### 1. Clone & install

```bash
git clone <your-repo-url>
cd ai-summarizer
pip install -r requirements.txt
```

### 2. Set your API key

```bash
# Option A — environment variable
export ANTHROPIC_API_KEY="sk-ant-..."

# Option B — Streamlit secrets (recommended)
# Edit .streamlit/secrets.toml and add:
# ANTHROPIC_API_KEY = "sk-ant-..."
```

### 3. Run the Streamlit app

```bash
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

### 4. (Optional) Run the FastAPI backend separately

```bash
uvicorn backend:app --reload --port 8000
```

Swagger docs → [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Deploy to Streamlit Cloud (free)

1. Push this folder to a **public or private GitHub repo**.
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**.
3. Select your repo, branch, and set **Main file path** to `app.py`.
4. Click **Advanced settings → Secrets** and paste:
   ```toml
   ANTHROPIC_API_KEY = "sk-ant-..."
   ```
5. Click **Deploy** — done! 🎉

---

## API Reference (FastAPI)

### `POST /summarize`

```json
{
  "content": "Your long text here...",
  "summary_length": "medium",   // "short" | "medium" | "detailed"
  "summary_style": "paragraph", // "paragraph" | "bullets" | "tldr"
  "focus_area": "risks"         // optional
}
```

**Response:**

```json
{
  "summary": "...",
  "key_points": ["...", "..."],
  "word_count_original": 1200,
  "word_count_summary": 210,
  "compression_ratio": 82.5
}
```

### `GET /health`

```json
{ "status": "ok", "service": "AI Content Summarizer" }
```

---

## Tech Stack

- **Frontend** — [Streamlit](https://streamlit.io)
- **Backend API** — [FastAPI](https://fastapi.tiangolo.com) + [Uvicorn](https://www.uvicorn.org)
- **AI Model** — [Anthropic Claude](https://www.anthropic.com) (`claude-sonnet-4-20250514`)
- **Data validation** — [Pydantic v2](https://docs.pydantic.dev)

---

## Notes

- `app.py` calls Claude **directly** — no separate backend needed for Streamlit Cloud.
- `backend.py` is a standalone FastAPI service useful if you want to expose the summarizer as a REST API for other clients.
- The `.streamlit/secrets.toml` file is git-ignored. Never commit your API key.
