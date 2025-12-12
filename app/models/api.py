from typing import Dict, List, Any, Optional
from pydantic import BaseModel

class GraphCreateRequest(BaseModel):
    nodes: Dict[str, str]  # node_name -> tool_name
    edges: Dict[str, Any]  # node_name -> target_node_name OR dict for branching
    start_node: str

class GraphCreateResponse(BaseModel):
    graph_id: str

class GraphRunRequest(BaseModel):
    graph_id: str
    initial_state: Dict[str, Any]

class GraphRunResponse(BaseModel):
    run_id: str
    final_state: Dict[str, Any]
    execution_log: List[Dict[str, Any]]

class GraphStateResponse(BaseModel):
    run_id: str
    status: str
    current_state: Dict[str, Any]
    history: List[Dict[str, Any]]
