from typing import Any, Dict, Callable
from app.engine.registry import ToolRegistry

class Node:
    def __init__(self, name: str, tool_name: str):
        self.name = name
        self.tool_name = tool_name

    def execute(self, state: Dict[str, Any]) -> Dict[str, Any]:
        tool = ToolRegistry.get_tool(self.tool_name)
        if not tool:
            raise ValueError(f"Tool '{self.tool_name}' not found for node '{self.name}'")
        
        # Execute the tool with the current state
        # The tool is expected to return a modified state or a new state
        return tool(state)
