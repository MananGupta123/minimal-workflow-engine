import uuid
from fastapi import FastAPI, HTTPException
from app.models.api import (
    GraphCreateRequest, GraphCreateResponse,
    GraphRunRequest, GraphRunResponse,
    GraphStateResponse
)
from app.engine.graph import Graph
from app.engine.executor import GraphExecutor
from app.db.storage import storage
from app.workflows.code_review_agent import register_workflow_tools, get_code_review_graph_config

app = FastAPI(title="Minimal Workflow Engine")

@app.on_event("startup")
def startup_event():
    register_workflow_tools()
    
    # Pre-create the code review graph for convenience
    nodes, edges, start_node = get_code_review_graph_config()
    graph = Graph(nodes, edges, start_node)
    storage.save_graph("code-review", graph)
    print("Registered 'code-review' graph.")

@app.post("/graph/create", response_model=GraphCreateResponse)
def create_graph(request: GraphCreateRequest):
    graph_id = str(uuid.uuid4())
    try:
        graph = Graph(request.nodes, request.edges, request.start_node)
        storage.save_graph(graph_id, graph)
        return GraphCreateResponse(graph_id=graph_id)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/graph/run", response_model=GraphRunResponse)
def run_graph(request: GraphRunRequest):
    graph = storage.get_graph(request.graph_id)
    if not graph:
        raise HTTPException(status_code=404, detail="Graph not found")
    
    executor = GraphExecutor(graph)
    try:
        result = executor.run(request.initial_state)
        storage.save_run(result.run_id, result)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/graph/state/{run_id}", response_model=GraphStateResponse)
def get_run_state(run_id: str):
    run = storage.get_run(run_id)
    if not run:
        raise HTTPException(status_code=404, detail="Run not found")
    
    return GraphStateResponse(
        run_id=run.run_id,
        status="completed", # Simple implementation assumes sync execution
        current_state=run.final_state,
        history=run.execution_log
    )

@app.get("/")
def read_root():
    return {"message": "Welcome to the Minimal Workflow Engine"}
