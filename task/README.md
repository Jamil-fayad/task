# 🎫 Ticket Orchestration Agent — Backend

A **Multi-Agent AI backend** for processing support tickets using [LangGraph](https://github.com/langchain-ai/langgraph) and **GPT-4o**. It classifies tickets, extracts structured fields, and drafts professional responses — all in a single pipeline.

---

## 🏗️ Architecture

```
Input Text
    │
    ▼
[Security Guardrail]  ← sanitize_input() + redact_pii()
    │
    ▼
[Classify Node]  ← GPT-4o → category + severity
    │
    ▼
[Extract Node]   ← GPT-4o → structured fields (error codes, dates, IDs...)
    │
    ▼
[Generate Node]  ← GPT-4o → draft response
    │
    ▼
Output State
```

---

## 📁 Project Structure

```
task/
├── app/
│   ├── graph/
│   │   ├── state.py       # TicketState (TypedDict)
│   │   ├── nodes.py       # Classify, Extract, Generate nodes
│   │   └── wrapper.py     # LangGraph compilation
│   ├── utils/
│   │   └── security.py    # Input sanitization & PII redaction
│   └── models.py          # Pydantic request/response models
├── cli.py                 # Interactive CLI for testing
├── requirements.txt
└── .env                   # API keys (not committed)
```

---

## ⚙️ Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure environment
Create a `.env` file in the project root:
```env
OPENAI_API_KEY=sk-...
```

---

## 🚀 Running the CLI

```bash
python cli.py
```

**Example session:**
```
Ticket Orchestration CLI (Type 'exit' to quit)
---------------------------------------------

Enter ticket text: My payment failed and it's urgent!

Processing...

--- Result ---
Category: Billing
Severity: High
Extracted Fields: {'issue': 'payment failed'}

Draft Response:
We sincerely apologize for the urgency of this situation...
```

**Commands:** Type `exit`, `quit`, or `q` to stop.

---

## 🔒 Security Features

| Feature | Implementation |
|---|---|
| Input Sanitization | HTML escaping + control character removal |
| PII Redaction | Regex-based email & phone masking |
| Prompt Injection Guard | Sanitized before any LLM call |

---

## 🧪 Test Inputs

| Scenario | Sample Input |
|---|---|
| 🔴 Critical Outage | `"Production is down, we're losing money every minute!"` |
| 💳 Billing | `"I was charged twice on Feb 15th, account ACC-48291"` |
| 🔧 Bug Report | `"Export fails with ERR-5042 after the Feb 10 update"` |
| 😊 Feedback | `"The new dashboard is fantastic, great work!"` |
| 🔐 Account | `"Can't log in, need access urgently for a meeting"` |

---

## 🔗 Lovable Frontend Integration

The backend is designed to be consumed by a Lovable-built frontend. When deploying:

1. Wrap the graph in a **FastAPI** endpoint (see `app/models.py` for schemas)
2. Set `CORS` to allow your Lovable domain
3. POST to `/process-ticket` with `{ "text": "..." }`

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `langgraph` | Multi-agent state graph orchestration |
| `langchain-openai` | GPT-4o integration |
| `pydantic` | Data validation & schemas |
| `python-dotenv` | Environment variable loading |
