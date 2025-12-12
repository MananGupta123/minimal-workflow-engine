import uvicorn
import sys

try:
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False)
except Exception as e:
    print(f"Uvicorn failed: {e}")
    sys.exit(1)
