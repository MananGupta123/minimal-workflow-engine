import requests
import time
import json

BASE_URL = "http://127.0.0.1:8000"

def test_code_review_agent():
    payload = {
        "graph_id": "code-review",
        "initial_state": {
            "code": "def foo():\n    pass\n\ndef bar():\n    print('hi')",
            "threshold": 90,
            "quality_score": 50 # Start low to force loops
        }
    }
    
    with open("test_results.txt", "w") as f:
        f.write("\n--- Testing Code Review Agent ---\n")
        try:
            response = requests.post(f"{BASE_URL}/graph/run", json=payload)
            response.raise_for_status()
            data = response.json()
            
            f.write(f"Run ID: {data['run_id']}\n")
            f.write(f"Final State Quality Score: {data['final_state'].get('quality_score')}\n")
            f.write(f"Final Status: {data['final_state'].get('status')}\n")
            
            f.write("\nExecution Log:\n")
            for step in data['execution_log']:
                f.write(f"Step {step['step']}: {step['node']} -> {step['status']}\n")
                if step['node'] == 'gate':
                    f.write(f"  Gate Status: {step['output_state'].get('status')}\n")
                if step['node'] == 'improve':
                    f.write(f"  Improved Score: {step['output_state'].get('quality_score')}\n")

        except Exception as e:
            f.write(f"Error: {e}\n")
            if hasattr(e, 'response') and e.response:
                f.write(e.response.text + "\n")

if __name__ == "__main__":
    # Wait for server to start
    time.sleep(2)
    test_code_review_agent()
