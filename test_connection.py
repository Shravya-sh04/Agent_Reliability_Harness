import requests
import time

url = "http://localhost:11434/api/chat"

body = {
    "model": "qwen2.5:3b",
    "messages": [
        {"role": "user", "content": "Reply with OK"}
    ],
    "stream": False
}

print("Connecting to Ollama...", flush=True)

start = time.time()

try:
    response = requests.post(url, json=body, timeout=300)
    print("Status:", response.status_code)
    print("Response:", response.json())
    print("Time:", round(time.time() - start, 2), "seconds")

except Exception as e:
    print("ERROR:", repr(e))