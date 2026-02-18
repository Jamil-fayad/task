from langgraph.graph import StateGraph, END
from app.graph.state import TicketState
from app.graph.nodes import classify_node, extract_node, generate_node

def create_ticket_graph():
    """Constructs and compiles the LangGraph workflow."""
    workflow = StateGraph(TicketState)
    
    # Add Nodes
    workflow.add_node("classify", classify_node)
    workflow.add_node("extract", extract_node)
    workflow.add_node("generate", generate_node)
    
    # Define Edges
    workflow.set_entry_point("classify")
    workflow.add_edge("classify", "extract")
    workflow.add_edge("extract", "generate")
    workflow.add_edge("generate", END)
    
    # Compile
    app = workflow.compile()
    return app

# Singleton instance for import
ticket_workflow = create_ticket_graph()
