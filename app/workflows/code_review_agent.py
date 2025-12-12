import random
from typing import Dict, Any
from app.engine.registry import registry

# --- Tool Definitions ---

def extract_functions(state: Dict[str, Any]) -> Dict[str, Any]:
    """Simulates extracting functions from code."""
    code = state.get("code", "")
    # Mock extraction
    functions = [line.strip() for line in code.split("\n") if line.strip().startswith("def ")]
    state["functions"] = functions
    print(f"[Extract] Found {len(functions)} functions.")
    return state

def check_complexity(state: Dict[str, Any]) -> Dict[str, Any]:
    """Simulates checking cyclomatic complexity."""
    # Mock complexity check
    complexity_score = random.randint(1, 15)
    state["complexity_score"] = complexity_score
    print(f"[Complexity] Score: {complexity_score}")
    return state

def detect_issues(state: Dict[str, Any]) -> Dict[str, Any]:
    """Detects basic issues."""
    issues = []
    if state.get("complexity_score", 0) > 10:
        issues.append("High complexity detected.")
    
    if "functions" in state and len(state["functions"]) == 0:
        issues.append("No functions found.")
        
    state["issues"] = issues
    print(f"[Issues] Found {len(issues)} issues.")
    return state

def suggest_improvements(state: Dict[str, Any]) -> Dict[str, Any]:
    """Suggests improvements and 'fixes' the code to improve score."""
    issues = state.get("issues", [])
    if issues:
        print(f"[Improvements] Suggesting fixes for: {', '.join(issues)}")
        # Simulate fixing by lowering complexity or adding functions
        state["complexity_score"] = max(1, state.get("complexity_score", 10) - 3)
        if "No functions found." in issues:
             state["code"] += "\ndef new_function(): pass"
    
    # Recalculate quality score
    # Simple formula: 100 - (complexity * 5) - (len(issues) * 10)
    # But for the loop to work, we need to update the metric that the loop checks.
    # Let's define a 'quality_score'
    
    # Mock quality score improvement
    current_score = state.get("quality_score", 50)
    new_score = min(100, current_score + 15)
    state["quality_score"] = new_score
    print(f"[Improve] New Quality Score: {new_score}")
    
    return state

def check_quality_gate(state: Dict[str, Any]) -> Dict[str, Any]:
    """Evaluates if the quality is sufficient."""
    score = state.get("quality_score", 0)
    threshold = state.get("threshold", 80)
    
    if score >= threshold:
        state["status"] = "passed"
    else:
        state["status"] = "failed"
    
    print(f"[Gate] Score {score} vs Threshold {threshold} -> {state['status']}")
    return state

# --- Registration ---

def register_workflow_tools():
    registry.register("extract_functions", extract_functions)
    registry.register("check_complexity", check_complexity)
    registry.register("detect_issues", detect_issues)
    registry.register("suggest_improvements", suggest_improvements)
    registry.register("check_quality_gate", check_quality_gate)

# --- Graph Definition ---

def get_code_review_graph_config():
    nodes = {
        "extract": "extract_functions",
        "complexity": "check_complexity",
        "issues": "detect_issues",
        "gate": "check_quality_gate",
        "improve": "suggest_improvements"
    }
    
    edges = {
        "extract": "complexity",
        "complexity": "issues",
        "issues": "gate",
        "gate": {
            "key": "status",
            "branches": {
                "passed": None, # End
                "failed": "improve"
            }
        },
        "improve": "gate" # Loop back to check if improvements were enough
        # Actually, after improve, we might want to re-run checks, but for simplicity let's loop to gate 
        # or loop back to complexity?
        # The prompt says "Loop until quality_score >= threshold".
        # If we loop back to 'gate', we rely on 'improve' to update the score.
        # Let's loop back to 'gate' for simplicity as 'improve' updates the score.
    }
    
    return nodes, edges, "extract"
