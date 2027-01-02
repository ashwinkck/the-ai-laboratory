
import requests
import json

URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": "Explain how a neural network learns."
        }
    ],
    "stream": True
}

print("\nQWEN IS THINKING...\n")

with requests.post(
    URL,
    json=payload,
    stream=True,
    timeout=180
) as response:

    response.raise_for_status()

    for line in response.iter_lines():

        if line:
            data = json.loads(line)

            if "message" in data:
                content = data["message"]["content"]

                print(content, end="", flush=True)

print("\n\nGeneration completed.")
