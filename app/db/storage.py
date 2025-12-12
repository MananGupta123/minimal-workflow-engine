from typing import Dict, Any, Optional
from app.engine.graph import Graph
from app.models.api import GraphRunResponse

class Storage:
    _instance = None
    _graphs: Dict[str, Graph] = {}
    _runs: Dict[str, GraphRunResponse] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Storage, cls).__new__(cls)
        return cls._instance

    @classmethod
    def save_graph(cls, graph_id: str, graph: Graph):
        cls._graphs[graph_id] = graph

    @classmethod
    def get_graph(cls, graph_id: str) -> Optional[Graph]:
        return cls._graphs.get(graph_id)

    @classmethod
    def save_run(cls, run_id: str, run_data: GraphRunResponse):
        cls._runs[run_id] = run_data

    @classmethod
    def get_run(cls, run_id: str) -> Optional[GraphRunResponse]:
        return cls._runs.get(run_id)

storage = Storage()
