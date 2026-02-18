import os
import json
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from app.graph.state import TicketState

# Lazy LLM getter — ensures OPENAI_API_KEY is read after dotenv loads
_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = ChatOpenAI(model="gpt-4o", api_key=os.environ.get("OPENAI_API_KEY"))
    return _llm


# ─── Node 1: Classify ────────────────────────────────────────────────────────

def classify_node(state: TicketState) -> TicketState:
    """Uses GPT-4o to classify the ticket category and severity."""
    prompt = ChatPromptTemplate.from_template(
        """You are a support ticket classifier. Analyze the ticket below and respond with ONLY a JSON object.

Ticket: {text}

Respond with exactly this JSON (no markdown, no extra text):
{{"category": "<one of: Technical Support, Billing, Account, Feedback, General>", "severity": "<one of: High, Standard>"}}

Use "High" severity only if the ticket mentions urgency, critical failure, or emergency."""
    )
    chain = prompt | get_llm()
    try:
        response = chain.invoke({"text": state["text"]})
        result = json.loads(response.content.strip())
        state["category"] = result.get("category", "General")
        state["severity"] = result.get("severity", "Standard")
    except Exception:
        state["category"] = "General"
        state["severity"] = "Standard"
    return state


# ─── Node 2: Extract ─────────────────────────────────────────────────────────

def extract_node(state: TicketState) -> TicketState:
    """Uses GPT-4o to extract structured fields from the ticket."""
    prompt = ChatPromptTemplate.from_template(
        """Extract key information from this support ticket. Respond with ONLY a JSON object.

Ticket: {text}

Extract any relevant fields such as product name, error code, account ID, date, or other specifics.
If nothing is found, return an empty object {{}}.
Respond with exactly a flat JSON object (no markdown, no extra text)."""
    )
    chain = prompt | get_llm()
    try:
        response = chain.invoke({"text": state["text"]})
        state["fields"] = json.loads(response.content.strip())
    except Exception:
        state["fields"] = {}
    return state


# ─── Node 3: Generate ────────────────────────────────────────────────────────

def generate_node(state: TicketState) -> TicketState:
    """Uses GPT-4o to draft a professional response to the ticket."""
    prompt = ChatPromptTemplate.from_template(
        """You are a professional customer support agent. Draft a concise, empathetic response to this ticket.

Category: {category}
Severity: {severity}
Ticket: {text}
Extracted Info: {fields}

If severity is High, acknowledge urgency and assure immediate action.
Write only the response text, no subject line or metadata."""
    )
    chain = prompt | get_llm()
    try:
        response = chain.invoke({
            "category": state["category"],
            "severity": state["severity"],
            "text": state["text"],
            "fields": state["fields"],
        })
        state["draft"] = response.content
    except Exception as e:
        state["draft"] = f"Error generating draft: {e}"
    return state
