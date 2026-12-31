import requests
import json


URL = "http://localhost:11434/api/chat"

MODEL = "qwen2.5:3b"

prompt = """
    Write a Python implementation of gradient descent from scratch using Numpy.
    Explain each mathematical operation
    """

payload = {
    "model": MODEL,
    "messages": [
        {
            "role":"user",
            "content": prompt
        }
    ],
    "stream": False
}

response = requests.post(
    URL,
    json=payload,
    timeout=180
)

response.raise_for_status()

result = response.json()

print("\n QWEN RESPONSE:\n")
print(result["message"]["content"])

print("\n -- PERFOMANCE METRICS --")
print("Total duration:", result.get("total_duration"))
print("Prompt tokens:", result.get("prompt_eval_count"))
print("Generated tokens:", result.get("eval_count"))

