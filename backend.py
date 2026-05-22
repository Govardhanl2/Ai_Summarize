"""
FastAPI backend for AI-powered content summarizer.
Handles summarization requests via Groq API.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from groq import Groq
import os
import re
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Content Summarizer API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ── Request / Response Models ─────────────────────────────────────────────────

class SummarizeRequest(BaseModel):
    content: str
    summary_length: str = "medium"   # short | medium | detailed
    summary_style: str = "paragraph" # paragraph | bullets | tldr
    focus_area: Optional[str] = None # optional custom instruction

class SummarizeResponse(BaseModel):
    summary: str
    key_points: list[str]
    word_count_original: int
    word_count_summary: int
    compression_ratio: float

# ── Helper ────────────────────────────────────────────────────────────────────

LENGTH_INSTRUCTIONS = {
    "short":    "Keep it under 80 words.",
    "medium":   "Aim for 150–250 words.",
    "detailed": "Aim for 300–500 words.",
}

STYLE_INSTRUCTIONS = {
    "paragraph": "Write in clear, flowing prose paragraphs.",
    "bullets":   "Use concise bullet points (•) for every idea.",
    "tldr":      "Start with a one-sentence TL;DR, then 2–3 supporting sentences.",
}

# ── Endpoint ──────────────────────────────────────────────────────────────────

@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(req: SummarizeRequest):
    if len(req.content.strip()) < 50:
        raise HTTPException(status_code=400, detail="Content too short to summarize (min 50 characters).")

    length_hint = LENGTH_INSTRUCTIONS.get(req.summary_length, LENGTH_INSTRUCTIONS["medium"])
    style_hint  = STYLE_INSTRUCTIONS.get(req.summary_style,  STYLE_INSTRUCTIONS["paragraph"])
    focus_hint  = f"\nPay special attention to: {req.focus_area}" if req.focus_area else ""

    prompt = f"""You are an expert content analyst. Summarize the following content.

Instructions:
- {length_hint}
- {style_hint}{focus_hint}

After the summary, output exactly this block (no extra text):
KEY_POINTS_START
• <point 1>
• <point 2>
• <point 3>
KEY_POINTS_END

Content to summarize:
\"\"\"
{req.content}
\"\"\"
"""

    message = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )

    raw = message.choices[0].message.content.strip()

    # Split summary from key-points block
    if "KEY_POINTS_START" in raw and "KEY_POINTS_END" in raw:
        summary_part = raw[:raw.index("KEY_POINTS_START")].strip()
        kp_block     = raw[raw.index("KEY_POINTS_START") + len("KEY_POINTS_START"):
                           raw.index("KEY_POINTS_END")].strip()
        key_points   = [line.lstrip("•- ").strip()
                        for line in kp_block.splitlines() if line.strip()]
    else:
        summary_part = raw
        key_points   = []

    original_words = len(req.content.split())
    summary_words  = len(summary_part.split())
    ratio          = round((1 - summary_words / max(original_words, 1)) * 100, 1)

    return SummarizeResponse(
        summary=summary_part,
        key_points=key_points,
        word_count_original=original_words,
        word_count_summary=summary_words,
        compression_ratio=ratio,
    )


@app.get("/health")
async def health():
    return {"status": "ok", "service": "AI Content Summarizer"}
