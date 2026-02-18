from fastapi import FastAPI, HTTPException, Depends
from dotenv import load_dotenv
from app.models import TicketRequest, TicketResponse
from app.graph.wrapper import ticket_workflow
from app.utils.security import sanitize_input, redact_pii
import os

# Load environment variables
load_dotenv()

app = FastAPI(
    title="Ticket Orchestration Agent",
    description="Multi-Agent Backend for Support Ticket Processing",
    version="1.0.0"
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "Ticket Orchestration"}

@app.post("/process-ticket", response_model=TicketResponse)
async def process_ticket(ticket: TicketRequest):
    """
    Processes a support ticket through the multi-agent workflow.
    """
    # 1. Security & sanitization
    safe_text = sanitize_input(ticket.text)
    
    # 2. Initialize State
    initial_state = {
        "text": safe_text,
        "category": None,
        "severity": None,
        "fields": {},
        "draft": None,
        "route": None
    }
    
    # 3. Invoke Graph
    try:
        final_state = ticket_workflow.invoke(initial_state)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Workflow execution failed: {str(e)}")
    
    # 4. Redaction of PII in response if necessary (e.g. if we were logging or storing)
    # For response mainly the draft matter, but let's redact fields just in case they carry PII
    
    redacted_fields = {k: redact_pii(v) if isinstance(v, str) else v for k, v in final_state.get('fields', {}).items()}
    
    response = TicketResponse(
        category=final_state.get('category'),
        severity=final_state.get('severity'),
        fields=redacted_fields,
        draft=final_state.get('draft'),
        route=final_state.get('route')
    )
    
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
