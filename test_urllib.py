import urllib.request
import json

url = "http://127.0.0.1:8000/graph/run"
payload = {
    "graph_id": "code-review",
    "initial_state": {
        "code": "def foo(): pass",
        "threshold": 90,
        "quality_score": 50
    }
}
data = json.dumps(payload).encode('utf-8')

req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})

try:
    with urllib.request.urlopen(req) as response:
        result = response.read().decode('utf-8')
        print(result)
        with open("test_results_urllib.txt", "w") as f:
            f.write(result)
except Exception as e:
    print(f"Error: {e}")
    with open("test_results_urllib.txt", "w") as f:
        f.write(f"Error: {e}")
