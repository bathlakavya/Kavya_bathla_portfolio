# Lab Document — Kavya Bathla Interactive Portfolio & Hybrid AI Platform

**Student:** Kavya Bathla  
**Program:** MCA (2026–Present), CHRIST (Deemed to be University), Delhi NCR Campus  
**Prior Degree:** BCA — Cloud Technology & Cybersecurity (2023–2026), PIET  
**Repository Package:** `kavya-portfolio` (Standalone HTML + Optional FastAPI Render Backend)  
**Email:** `Kavyabathla666@gmail.com` | **Phone:** `+91 9518080725` | **GitHub:** `github.com/bathlakavya`

---

## 1. Introduction

This project presents a **single-file, production-ready developer portfolio and interactive project showcase** built around a **Cryptographic Block-Grid** visual identity reflecting Kavya Bathla's core focus across **backend engineering, blockchain security, cloud infrastructure, and AI integration**.

Unlike a static résumé page, the platform combines:
- **Zero-dependency standalone deployment** (`index.html`) that works offline, on GitHub Pages, or as a Render Static Site.
- **Interactive Project Hover Previews** displaying custom UI mockups behind each project row.
- **Seven Working Client-Side Mini-Applications** inside an interactive sandbox modal:
  1. **VeriSetu (MedChain)** — Blockchain Healthcare Record & Consent Management simulator.
  2. **Stock Market Simulation** — Paper trading & live canvas trend analysis terminal.
  3. **KavyaCoin (ChainX Protocol)** — Proof-of-Stake block minting & validator simulator.
  4. **Finance Manager** — Personal income/expense tracker with category analytics & persistent storage.
  5. **TimeQuest** — Gamified Pomodoro & RPG quest XP tracker with streaks.
  6. **Hospital Appointment & Symptom Assistant** — Non-diagnostic triage flow & slot booking demo (Cognizance, IIT Roorkee concept).
  7. **Distributed Event Telemetry Pipeline** — Interactive FastAPI + Redis + PostgreSQL + LangChain API simulator.
- **Hybrid AI Agent (`kavya_agent`)** — Runs instantaneously client-side with zero API keys, and seamlessly upgrades to a live **Gemini / OpenAI LLM** when deployed with the optional FastAPI backend (`server.py`) on Render.
- **Downloadable Resume** — Both direct download of the original `Kavya_Bathla_Resume.docx` (also embedded as a base64 fallback so downloads work offline) and a formatted print-ready PDF résumé viewer.
- **Keyboard Command Palette (`Ctrl/Cmd + K`)** for rapid navigation and actions.

---

## 2. Tech Stack Information

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend Core** | HTML5, CSS3 (Custom Properties, Grid, Flexbox, Keyframes), Vanilla JavaScript (ES2022) | Zero-framework, fast single-file architecture |
| **Visuals & Motion** | HTML5 2D Canvas API, SVG, IntersectionObserver, CSS 3D transforms | Cryptographic Block-Grid background, stock charts, scroll reveals, reduced-motion support |
| **Typography** | Google Fonts (`Syne`, `JetBrains Mono`) with system fallbacks | Brand distinction between display typography and telemetry/code data |
| **Client Persistence** | Web Storage API (`localStorage`) | Persists Finance Manager transactions, TimeQuest XP/quests, VeriSetu ledger/consents, KavyaCoin blocks |
| **Crypto Primitives** | Web Crypto API (`crypto.subtle.digest` SHA-256) with deterministic fallback | Real SHA-256 block & record hashing in VeriSetu and KavyaCoin demos |
| **Backend (Optional)** | Python 3.11+, FastAPI `0.115.6`, Uvicorn `0.32.1`, Pydantic `2.10.3`, HTTPX `0.28.1` | Serves static assets, health checks, and `/api/chat` LLM proxy |
| **AI Integration** | Google Gemini API (`gemini-2.5-flash`) / OpenAI API (`gpt-4o-mini`) + Local Rule Engine | Hybrid chatbot with automatic graceful fallback |
| **Hosting & CI/CD** | Render (`render.yaml` Blueprint), Render Static Site, or GitHub Pages | Free static hosting or cloud web service deployment |

---

## 3. Database Operation

The application operates in a **hybrid storage model** designed so static hosting requires zero database provisioning while supporting structured, persistent state and future relational migration.

### 3.1 Client-Side Persistence (`localStorage`)

All interactive mini-app mutations follow a **Read → Validate → Mutate → Serialize → Persist** cycle:

| Storage Key | Schema / Fields | CRUD Operations |
| :--- | :--- | :--- |
| `kb_finance_v1` | `{ transactions: [{ id, type: "income"|"expense", category, amount, note, date }] }` | **Create** transaction, **Read** filtered/aggregated KPIs & category bars, **Delete** entry, **Reset** seed data |
| `kb_timequest_v1` | `{ xp, level, streak, completedCount, quests: [{ id, title, xp, done }] }` | **Create** quest, **Toggle** completion (+XP & level-up), **Update** timer rewards, **Delete** quest |
| `kb_verisetu_v1` | `{ grants: [{ id, provider, role, scope, active, updatedAt }], ledger: [{ block, hash, prevHash, event, actor, ts }] }` | **Create** encrypted record hash, **Update** grant/revoke access toggle (appends immutable audit block) |
| `kb_kavyacoin_v1` | `{ balance, staked, validator, chain: [{ index, prevHash, hash, tx, validator, reward, ts }] }` | **Update** stake amount, **Create** PoS-mined block (linked via `prevHash` + SHA-256) |
| `kb_portfolio_prefs_v1` | `{ reducedMotion: boolean }` | **Read/Update** accessibility animation preference |

### 3.2 Optional Production Database Mapping (PostgreSQL / SQLAlchemy)

When extending `server.py` into a full multi-user backend service, the client schemas map cleanly to normalized PostgreSQL tables:
- `users(id UUID PK, email UNIQUE, password_hash, role, created_at)`
- `consent_grants(id UUID PK, patient_id FK, provider_id FK, scope, is_active, updated_at)`
- `audit_blocks(block_index BIGSERIAL PK, prev_hash CHAR(64), record_hash CHAR(64), event_type, actor, created_at)`
- `transactions(id UUID PK, user_id FK, tx_type, category, amount NUMERIC(12,2), note, tx_date)`
- `quests(id UUID PK, user_id FK, title, xp_reward INT, status, completed_at)`
- `chat_logs(id BIGSERIAL PK, session_id, role, content, mode, created_at)` *(with PII redaction before storage)*

---

## 4. DFD Diagrams (Data Flow Diagrams)

### 4.1 Level 0 — Context Diagram

```mermaid
flowchart LR
    Visitor["Visitor / Recruiter / Student"]
    Portfolio["0.0 Kavya Bathla Interactive Portfolio System"]
    Storage[("Browser localStorage")]
    LLM["Optional Gemini / OpenAI API"]
    Resume["Resume & Lab Assets"]

    Visitor -->|"Navigation, Hover, Mini-App Inputs, Chat Queries, Ctrl+K"| Portfolio
    Portfolio -->|"Animated UI, Hover Previews, Live Demo State, Chat Replies"| Visitor
    Portfolio <-->|"Read / Write JSON State"| Storage
    Portfolio <-->|"POST /api/chat (Optional)"| LLM
    Resume -->|"Embedded DOCX / Print PDF Download"| Visitor
```

### 4.2 Level 1 — System Data Flow Diagram

```mermaid
flowchart TD
    User["User Browser"]
    P1["1.0 UI Shell, Block-Grid Canvas & Command Palette"]
    P2["2.0 Project Preview & Sandbox Engine"]
    P3["3.0 Cryptographic Hashing Module (SHA-256)"]
    P4["4.0 Hybrid AI Chatbot Router (kavya_agent)"]
    P5["5.0 Resume Download & Print Generator"]
    D1[("D1: localStorage State")]
    D2[("D2: Embedded Base64 Mockups & DOCX")]
    D3[("D3: Local Knowledge Base")]
    BE["FastAPI Backend (/api/chat)"]
    EXT["Gemini / OpenAI LLM API"]

    User -->|"Scroll, Click, Shortcuts"| P1
    P1 -->|"Hover / Launch Modal"| P2
    D2 -->|"Project UI Screenshots"| P2
    P2 <-->|"CRUD JSON"| D1
    P2 -->|"Record / Block Payload"| P3
    P3 -->|"64-char Hex Digest"| P2

    User -->|"Chat Prompt"| P4
    P4 -->|"Try API First (when hosted on Render)"| BE
    BE -->|"HTTPS + Server Env Key"| EXT
    EXT -->|"LLM Response"| BE
    BE -->|"JSON Reply or Fallback Signal"| P4
    D3 -->|"Zero-Key Intent Match"| P4
    P4 -->|"Escaped Safe Reply"| User

    User -->|"Download / Print Resume"| P5
    D2 -->|"Base64 DOCX Blob"| P5
    P5 -->|"Kavya_Bathla_Resume.docx / Print PDF"| User
```

*(Note: Open `LAB_DOCUMENT.html` in any browser to view the full print-ready formatted document with crisp inline SVG diagrams.)*

---

## 5. Cyber Security Measures

| Control Area | Implementation | Threat Mitigated |
| :--- | :--- | :--- |
| **XSS Prevention** | All user inputs (chat messages, transaction notes, quest titles, symptom text) are rendered via `textContent` or strictly HTML-escaped helper `escapeHtml()` — never unsanitized `innerHTML`. | Cross-Site Scripting (Stored & Reflected) |
| **Secret Management** | `GEMINI_API_KEY` and `OPENAI_API_KEY` exist exclusively in Render server environment variables inside `server.py`. Zero API keys are ever shipped in `index.html`. | Credential Leakage / API Abuse |
| **Input Validation** | Server enforces strict Pydantic schema validation (`role` regex `^(user|assistant|bot)$`, `message` length 1–1500 chars); client validates positive numeric amounts and bounded string lengths. | Injection, Oversized Payload DoS |
| **CORS Configuration** | Explicitly restricts methods (`GET`, `POST`, `OPTIONS`) and disables credentials (`allow_credentials=False`). | Cross-Origin Credential Exposure |
| **Cryptographic Integrity** | VeriSetu and KavyaCoin compute SHA-256 digests chaining `prevHash → hash`, demonstrating tamper-evident audit trails. | Tampering / Unverified Modifications |
| **Hybrid Privacy Model** | VeriSetu demonstrates storing only record hashes & consent metadata on-chain while medical payloads stay encrypted off-chain. | Sensitive Health Data Exposure (PII/PHI) |
| **Safe External Links** | All external links (`GitHub`, `LinkedIn`, `bathlakavya.github.io`) use `target="_blank" rel="noopener noreferrer"`. | Reverse Tabnabbing |
| **Resilient Fallback** | Backend errors/timeouts never expose stack traces or crash the UI; the client catches network failures and seamlessly falls back to local `kavya_agent`. | Information Disclosure / Availability Loss |
| **Production Hardening Checklist** | Add HTTP security headers (`Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`), rate limiting on `/api/chat` (e.g., `slowapi`), and HTTPS-only HSTS when deployed behind custom domains. | Clickjacking, MIME Sniffing, Brute-Force |

---

## 6. Deployment and Maintenance Details

### 6.1 Deployment Option A — Static HTML (Zero Cost, Zero Backend)
1. Upload `index.html` (and optionally `Kavya_Bathla_Resume.docx`) to **GitHub Pages**, **Netlify**, or **Render Static Site**.
2. All 7 interactive apps, hover UI mockups, downloadable DOCX resume fallback, and local `kavya_agent` work instantly with zero environment variables.

### 6.2 Deployment Option B — Render Web Service (with Live LLM Chatbot)
1. Push the repository folder to GitHub.
2. In Render Dashboard → **New → Blueprint** (auto-detects `render.yaml`) or **New → Web Service**:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn server:app --host 0.0.0.0 --port $PORT`
3. Configure optional environment variables:
   - `GEMINI_API_KEY` (default model: `gemini-2.5-flash`), or
   - `OPENAI_API_KEY` (default model: `gpt-4o-mini`).
4. Verify live health endpoint: `GET /api/health` → `{"status":"ok","node":"kavya_agent","llm_configured":true}`.

### 6.3 Maintenance & Operations Plan
- **Dependency Pinning:** Exact versions pinned in `requirements.txt`; review quarterly with `pip list --outdated` and Dependabot alerts.
- **Health Monitoring:** Configure Render health check path to `/api/health`; monitor HTTP 5xx rate and LLM timeout rate.
- **Content Updates:** Single-source project metadata (`PROJECTS` array) and chatbot knowledge object (`KB`) inside `index.html` allow updating projects, resume links, or education in minutes.
- **Backup & Rollback:** Maintain Git version tags (e.g., `v2.0.0`); Render supports one-click rollback to any prior deploy commit.
- **Accessibility & Performance:** Respects `prefers-reduced-motion`, includes manual motion toggle in `Ctrl+K`, caps background canvas node density on mobile viewports, and lazy-renders modal mini-apps only when opened.
- **Data Reset Controls:** Every interactive sandbox provides a clean Reset action so users/testers can clear `localStorage` state without affecting other tools.

---

*Prepared for academic submission — Kavya Bathla, 2026.*
