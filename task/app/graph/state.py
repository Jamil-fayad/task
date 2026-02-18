from typing import TypedDict, Dict, Any, Optional

class TicketState(TypedDict):
    text: str
    category: Optional[str]
    severity: Optional[str]
    fields: Dict[str, Any]
    draft: Optional[str]
    route: Optional[str]
