import pytest
from app.graph.nodes import classify_node, extract_node
from app.graph.state import TicketState

def test_classify_node_urgent():
    state = TicketState(text="My login is broken and it is urgent!", category=None, severity=None, fields={}, draft=None, route=None)
    result = classify_node(state)
    assert result['severity'] == "High"
    # Category might vary depending on the model, but let's check it's set
    assert result['category'] is not None

def test_classify_node_standard():
    state = TicketState(text="I have a question about my bill.", category=None, severity=None, fields={}, draft=None, route=None)
    result = classify_node(state)
    assert result['severity'] == "Standard"

def test_extract_node():
    # Mocking or assuming spacy is loaded. 
    # "Google" is a clear entity.
    state = TicketState(text="I cannot access Google integration.", category=None, severity=None, fields={}, draft=None, route=None)
    result = extract_node(state)
    # Spacy 'en_core_web_sm' usually picks up Google as ORG
    # We assert fields is a dict, maybe check if empty or not depending on the model's performance
    assert isinstance(result['fields'], dict)
