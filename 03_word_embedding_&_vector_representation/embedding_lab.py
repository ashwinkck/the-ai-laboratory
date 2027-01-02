import requests
import numpy as np

URL = "http://localhost:11434/api/embed"

MODEL = "nomic-embed-text"

text = "Artificial intelligence is fascinating."

payload = {
    "model":MODEL,
    "input": text
}

response = requests.post(
    URL,
    json=payload,
    timeout=120
)

response.raise_for_status() # checking the api errors

result = response.json()

embedding = result["embeddings"][0]

embedding = np.array(embedding) # converting python list into Numpy array

print("\nOriginal text:")
print(text)

print("\nEmbedding:")
print(embedding)

print("\nEmbedding dimensions:")
print(embedding.shape)

print("\nFirst 10 values:")
print(embedding[:10])

print("\nTotal numerical values:")
print(len(embedding))