import uuid
from typing import Dict, Any, List
from app.engine.graph import Graph
from app.models.api import GraphRunResponse

class GraphExecutor:
    def __init__(self, graph: Graph):
        self.graph = graph

    def run(self, initial_state: Dict[str, Any]) -> GraphRunResponse:
        run_id = str(uuid.uuid4())
        state = initial_state.copy()
        current_node_name = self.graph.start_node
        execution_log = []
        
        # Safety limit for loops
        max_steps = 50
        steps = 0

        while current_node_name and steps < max_steps:
            node = self.graph.get_node(current_node_name)
            if not node:
                # Should not happen if graph is valid
                break
            
            # Execute node
            try:
                # Log before execution
                execution_log.append({
                    "step": steps,
                    "node": current_node_name,
                    "status": "started",
                    "state_snapshot": state.copy() # Snapshot before
                })
                
                new_state = node.execute(state)
                if new_state:
                    state = new_state
                
                # Log after execution
                execution_log[-1]["status"] = "completed"
                execution_log[-1]["output_state"] = state.copy()
                
            except Exception as e:
                execution_log[-1]["status"] = "failed"
                execution_log[-1]["error"] = str(e)
                raise e

            # Determine next node
            next_node_name = self.graph.get_next_node(current_node_name, state)
            current_node_name = next_node_name
            steps += 1

        return GraphRunResponse(
            run_id=run_id,
            final_state=state,
            execution_log=execution_log
        )
