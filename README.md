# Minimal Workflow Engine

A clean and modular workflow/graph engine built with Python and FastAPI. It supports nodes, edges, shared state, branching, and looping.

## Features

- **Nodes**: Python functions that accept and return a shared state.
- **Edges**: Define transitions between nodes, including conditional branching.
- **State**: Global mutable state passed through the workflow.
- **Looping**: Support for loops based on state conditions.
- **Tool Registry**: Register custom functions to be used as nodes.
- **API**: FastAPI endpoints to create and run graphs.

## Project Structure

```
/app
    main.py                 # FastAPI application entry point
    engine/
        graph.py            # Graph data structure
        node.py             # Node wrapper
        executor.py         # Workflow executor logic
        registry.py         # Tool registry
    workflows/
        code_review_agent.py # Sample workflow implementation
    models/
        state.py            # State models
        api.py              # API request/response models
    db/
        storage.py          # In-memory storage
```

## How to Run

1.  **Install Dependencies**:
    ```bash
    pip install fastapi uvicorn pydantic
    ```

2.  **Run the Server**:
    ```bash
    uvicorn app.main:app --reload
    ```

    The server will start at `http://127.0.0.1:8000`.

## API Usage

### 1. Run the Sample Code Review Agent

The project comes with a pre-registered graph named `code-review`.

**Endpoint**: `POST /graph/run`

**Request Body**:
```json
{
  "graph_id": "code-review",
  "initial_state": {
    "code": "def hello():\n    print('Hello world')",
    "threshold": 90
  }
}
```

**Response**:
Returns the final state and the execution log showing the path taken.

### 2. Create a Custom Graph

**Endpoint**: `POST /graph/create`

**Request Body**:
```json
{
  "nodes": {
    "node1": "extract_functions",
    "node2": "check_complexity"
  },
  "edges": {
    "node1": "node2"
  },
  "start_node": "node1"
}
```

### 3. Get Run State

**Endpoint**: `GET /graph/state/{run_id}`

## Sample Workflow: Code Review Agent

The included "Code Review Mini-Agent" demonstrates the engine's capabilities:

1.  **Extract**: Finds functions in the code.
2.  **Complexity**: Assigns a random complexity score.
3.  **Issues**: Detects issues based on complexity.
4.  **Gate**: Checks if `quality_score` >= `threshold`.
    - If **Passed**: Ends the workflow.
    - If **Failed**: Goes to **Improve**.
5.  **Improve**: Modifies the state (simulating fixes) and increases the quality score, then loops back to **Gate**.

## Future Improvements

- **Persistence**: Replace in-memory storage with a database (SQLite/Postgres).
- **Async Execution**: Make the executor async to handle long-running tasks without blocking.
- **Background Tasks**: Use Celery or similar for background workflow execution.
- **WebSockets**: Stream execution logs in real-time.
- **Visual Editor**: A frontend to design graphs visually.
