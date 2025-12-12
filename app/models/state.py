from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class BaseState(BaseModel):
    """
    Base class for workflow state.
    Users can extend this or just use a Dict.
    """
    data: Dict[str, Any] = Field(default_factory=dict)

    class Config:
        arbitrary_types_allowed = True
