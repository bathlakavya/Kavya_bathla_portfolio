# Kavya Bathla — Interactive Portfolio & Hybrid AI Platform

A self-contained, single-file HTML portfolio built around a **Cryptographic Block-Grid** visual identity, featuring custom hover UI mockup previews, **7 working interactive project sandboxes**, an offline-safe downloadable resume (`.docx` + Print-to-PDF viewer), a `Ctrl/Cmd + K` command palette, a **Hybrid AI Agent (`kavya_agent`)**, and an academic **Lab Document**.

## Repository Contents
- `index.html` — 100% standalone portfolio (all CSS, JS, 7 compressed base64 UI mockup screenshots, and embedded base64 `.docx` resume download fallback).
- `Kavya_Bathla_Resume.docx` — Original uploaded resume file.
- `LAB_DOCUMENT.html` — Print-ready submission Lab Document with inline SVG DFD Level 0 & Level 1 diagrams (Introduction, Tech Stack, Database Operation, DFD Diagram, Cyber Security Measures, Deployment & Maintenance).
- `LAB_DOCUMENT.md` — Markdown edition of the Lab Document (with Mermaid DFD diagrams for GitHub rendering).
- `server.py`, `requirements.txt`, `render.yaml` — Optional FastAPI backend to deploy on **Render** with a live Gemini (`GEMINI_API_KEY`) or OpenAI (`OPENAI_API_KEY`) chatbot.
- `assets/` — High-resolution source mockup screenshots for all 7 projects.

## Option 1: Deploy as HTML Only (Zero Backend, Free)
Upload `index.html` (and optionally `Kavya_Bathla_Resume.docx` & `LAB_DOCUMENT.html`) to **GitHub Pages**, **Netlify**, or **Render Static Site**. Everything—including all 7 interactive apps, hover previews, `.docx` resume download, and local `kavya_agent`—works instantly without API keys.

## Option 2: Deploy on Render with Live LLM Chatbot
1. Push this folder to a GitHub repository.
2. On [Render](https://render.com), choose **New → Blueprint** (auto-detects `render.yaml`) or **New → Web Service**.
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn server:app --host 0.0.0.0 --port $PORT`
3. Add either environment variable:
   - `GEMINI_API_KEY` (default model: `gemini-2.5-flash`), or
   - `OPENAI_API_KEY` (default model: `gpt-4o-mini`).
4. Verify `GET /api/health`. If no key is set or the API is unreachable, the frontend automatically falls back to the built-in local `kavya_agent` engine.

## Run Locally
```bash
pip install -r requirements.txt
export GEMINI_API_KEY=your_key_here   # optional
uvicorn server:app --reload --port 8000
```
Open `http://localhost:8000`.
