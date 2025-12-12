from typing import Callable, Dict, Any

class ToolRegistry:
    _instance = None
    _tools: Dict[str, Callable] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ToolRegistry, cls).__new__(cls)
        return cls._instance

    @classmethod
    def register(cls, name: str, func: Callable):
        """Register a tool function."""
        cls._tools[name] = func

    @classmethod
    def get_tool(cls, name: str) -> Callable:
        """Get a tool by name."""
        return cls._tools.get(name)

    @classmethod
    def list_tools(cls) -> Dict[str, Callable]:
        return cls._tools

# Global registry instance
registry = ToolRegistry()
