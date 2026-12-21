"""
Optional Render-ready FastAPI backend for Kavya Bathla's Portfolio.

- Serves the standalone `index.html` (and `Kavya_Bathla_Resume.pdf` if present).
- Exposes `POST /api/chat`:
    * Uses Gemini API (`GEMINI_API_KEY`) when configured on Render / locally.
    * Gracefully returns `{"mode": "fallback", "reply": null}` when no API key
      is set so the browser seamlessly falls back to the built-in smart engine.
- Exposes `GET /api/health` for Render health checks.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import List, Optional

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent

SYSTEM_PROMPT = """You are kavya_agent, the crisp, sharp, helpful AI assistant embedded on Kavya Bathla's developer portfolio.
Answer strictly and accurately using Kavya's real background below. Be concise (usually 3-8 lines or crisp bullet points), friendly, technically credible, and honest about what is academic/simulated vs. deployed. Do not fabricate metrics, jobs, or degrees.

Profile:
- Name: Kavya Bathla
- Location: Delhi NCR, India
- Email: Kavyabathla666@gmail.com | Phone: +91 9518080725
- Links: github.com/bathlakavya | linkedin.com/in/kavya-bathla-3557391a3 | bathlakavya.github.io
- Goal: Seeking an entry-level Software Engineering role (Backend, Full-Stack, or AI Integration) or internship.

Education:
- MCA (Master of Computer Applications), CHRIST (Deemed to be University), Delhi NCR Campus — 2026–Present
- BCA (Bachelor of Computer Applications), Panipat Institute of Engineering & Technology (PIET), Specialization: Cloud Technology & Cybersecurity — 2023–2026
  Coursework: DBMS, Network Security, Cloud Computing, Software Engineering, Data Structures

Technical Skills:
- Languages: Java, Python, C++, SQL, JavaScript
- Backend & Web: FastAPI, REST APIs, React.js, HTML/CSS
- Blockchain: Solidity, smart contracts, Proof-of-Stake basics, on-chain/off-chain data design
- AI & GenAI: LLM APIs, chatbot development, prompt writing, ChatGPT/Copilot workflows
- Cloud: AWS, Microsoft Azure
- Data: Python, pandas, Excel, data analysis
- Tools & Fundamentals: Git/GitHub, Linux (basics), OS layers, computer networking, cybersecurity fundamentals

Projects:
1. VeriSetu (MedChain) — Blockchain-Based Healthcare Record & Consent Management Platform (Academic Project). Hybrid model: metadata, record hashes, and consent grant/revocation audit trail on-chain; medical records stay encrypted off-chain for privacy & integrity.
2. Stock Market Simulation (Paper Trading App) — React.js front-end app simulating paper trades, portfolio tracking, buy/sell orders, and real-time trend analysis.
3. KavyaCoin (ChainX Protocol) — Custom cryptocurrency built from scratch in Solidity with Proof-of-Stake consensus, validator selection, and smart contract token transfer logic.
4. Finance Manager — Personal cashflow, expense tracking, budgeting, and category analytics dashboard (live interactive demo built into portfolio).
5. TimeQuest — Gamified Pomodoro & RPG quest productivity tracker with XP, levels, and streak tracking (live interactive demo built into portfolio).
6. Hospital Appointment & Symptom Assistant — Hackathon concept presented at Commet & Cognizance, IIT Roorkee; patients enter symptoms for structured guidance and appointment booking (initial stage, non-diagnostic).
7. Distributed Event Telemetry Pipeline — Backend/cloud roadmap architecture combining FastAPI, PostgreSQL, Redis caching, Docker, AWS, and LangChain AI orchestration.

Leadership & Achievements:
- Technical Club Lead, PIET CodeConnect: led core organizing team, ran coding workshops, organized hackathons & tech events, mentored juniors.
- Participated in Commet and Cognizance Hackathon at IIT Roorkee.
- Organized several departmental tech events at PIET.
"""


class ChatMessage(BaseModel):
    role: str = Field(..., pattern="^(user|assistant|bot)$")
    text: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=1500)
    history: Optional[List[ChatMessage]] = None


app = FastAPI(title="Kavya Bathla Portfolio API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


@app.get("/api/health")
async def health():
    has_key = bool(os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY"))
    return {
        "status": "ok",
        "node": "kavya_agent",
        "llm_configured": has_key,
    }


@app.post("/api/chat")
async def chat(req: ChatRequest):
    gemini_key = os.getenv("GEMINI_API_KEY", "").strip()
    gemini_model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip()

    if gemini_key:
        contents = []
        if req.history:
            for item in req.history[-8:]:
                role = "user" if item.role == "user" else "model"
                contents.append({"role": role, "parts": [{"text": item.text[:800]}]})
        contents.append({"role": "user", "parts": [{"text": req.message}]})

        url = f"https://generativelanguage.googleapis.com/v1beta/models/{gemini_model}:generateContent"
        payload = {
            "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
            "contents": contents,
            "generationConfig": {"temperature": 0.5, "maxOutputTokens": 450},
        }
        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                resp = await client.post(url, params={"key": gemini_key}, json=payload)
                resp.raise_for_status()
                data = resp.json()
                text = (
                    data.get("candidates", [{}])[0]
                    .get("content", {})
                    .get("parts", [{}])[0]
                    .get("text", "")
                    .strip()
                )
                if text:
                    return {"mode": "gemini", "model": gemini_model, "reply": text}
        except Exception as exc:  # pragma: no cover
            return JSONResponse(
                status_code=200,
                content={"mode": "fallback", "reply": None, "error": str(exc)},
            )

    openai_key = os.getenv("OPENAI_API_KEY", "").strip()
    openai_model = os.getenv("OPENAI_MODEL", "gpt-4o-mini").strip()
    if openai_key:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        if req.history:
            for item in req.history[-8:]:
                role = "user" if item.role == "user" else "assistant"
                messages.append({"role": role, "content": item.text[:800]})
        messages.append({"role": "user", "content": req.message})

        try:
            async with httpx.AsyncClient(timeout=20.0) as client:
                resp = await client.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers={"Authorization": f"Bearer {openai_key}"},
                    json={"model": openai_model, "messages": messages, "temperature": 0.5, "max_tokens": 450},
                )
                resp.raise_for_status()
                data = resp.json()
                text = data["choices"][0]["message"]["content"].strip()
                if text:
                    return {"mode": "openai", "model": openai_model, "reply": text}
        except Exception as exc:  # pragma: no cover
            return JSONResponse(
                status_code=200,
                content={"mode": "fallback", "reply": None, "error": str(exc)},
            )

    return {"mode": "fallback", "reply": None}


@app.get("/Kavya_Bathla_Resume.docx")
async def resume_docx():
    docx_path = BASE_DIR / "Kavya_Bathla_Resume.docx"
    if docx_path.exists():
        return FileResponse(
            docx_path,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            filename="Kavya_Bathla_Resume.docx",
        )
    return JSONResponse(status_code=404, content={"error": "Resume DOCX not found"})


@app.get("/Kavya_Bathla_Resume.pdf")
async def resume_pdf():
    pdf_path = BASE_DIR / "Kavya_Bathla_Resume.pdf"
    if pdf_path.exists():
        return FileResponse(pdf_path, media_type="application/pdf", filename="Kavya_Bathla_Resume.pdf")
    docx_path = BASE_DIR / "Kavya_Bathla_Resume.docx"
    if docx_path.exists():
        return FileResponse(
            docx_path,
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            filename="Kavya_Bathla_Resume.docx",
        )
    return JSONResponse(status_code=404, content={"error": "Resume file not found"})


@app.get("/LAB_DOCUMENT.html")
async def lab_doc():
    doc_path = BASE_DIR / "LAB_DOCUMENT.html"
    if doc_path.exists():
        return FileResponse(doc_path, media_type="text/html")
    return JSONResponse(status_code=404, content={"error": "Lab document not found"})


@app.get("/")
async def root():
    return FileResponse(BASE_DIR / "index.html", media_type="text/html")
