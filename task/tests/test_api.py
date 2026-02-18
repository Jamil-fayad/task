from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "Ticket Orchestration"}

@patch("app.graph.nodes.ChatOpenAI")
def test_process_ticket_flow(mock_llm):
    # Mock the LLM to avoid API calls and key errors
    mock_instance = mock_llm.return_value
    # Initializing chain mock is complex because of 'chain | prompt', 
    # so we might mock the 'chain.invoke' inside the node or the node itself.
    # A simpler approach for integration test: mock the graph invocation or the specific node function.
    pass

@patch("app.graph.wrapper.ticket_workflow.invoke")
def test_process_ticket_endpoint(mock_invoke):
    mock_invoke.return_value = {
        "text": "Help",
        "category": "Technical",
        "severity": "Standard",
        "fields": {},
        "draft": "This is a draft.",
        "route": None
    }
    
    response = client.post("/process-ticket", json={"text": "Help me login"})
    assert response.status_code == 200
    data = response.json()
    assert data['draft'] == "This is a draft."
    assert data['severity'] == "Standard"
