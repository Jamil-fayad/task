from pydantic import BaseModel, Field
from typing import Dict, Optional, Any

class TicketRequest(BaseModel):
    text: str = Field(..., description="The raw text of the support ticket.")

class TicketResponse(BaseModel):
    category: Optional[str] = Field(None, description="Classified category of the ticket.")
    severity: Optional[str] = Field("Standard", description="Assessed severity level.")
    fields: Dict[str, Any] = Field(default_factory=dict, description="Extracted entities and structured data.")
    draft: Optional[str] = Field(None, description="Drafted response for the agent.")
    route: Optional[str] = Field(None, description="Routing decision if applicable.")
