from typing import Dict, Any, Union, List
from app.engine.node import Node

class Graph:
    def __init__(self, nodes: Dict[str, str], edges: Dict[str, Any], start_node: str):
        """
        nodes: dict of node_name -> tool_name
        edges: dict of source_node -> target (str or dict for branching)
        start_node: name of the starting node
        """
        self.nodes: Dict[str, Node] = {
            name: Node(name, tool_name) for name, tool_name in nodes.items()
        }
        self.edges = edges
        self.start_node = start_node

    def get_node(self, name: str) -> Node:
        return self.nodes.get(name)

    def get_next_node(self, current_node_name: str, state: Dict[str, Any]) -> str:
        transition = self.edges.get(current_node_name)
        
        if not transition:
            return None # End of workflow
            
        if isinstance(transition, str):
            return transition
        
        if isinstance(transition, dict):
            # Branching logic
            # Expecting format: { "key": "state_key_to_check", "branches": { "value1": "node_a", "default": "node_b" } }
            key = transition.get("key")
            branches = transition.get("branches", {})
            
            if key:
                val = state.get(key)
                # Convert val to string to match keys in branches if needed, or just lookup
                # We'll try exact match first, then string conversion
                if val in branches:
                    return branches[val]
                if str(val) in branches:
                    return branches[str(val)]
            
            # Fallback to default if present
            if "default" in branches:
                return branches["default"]
                
        return None
