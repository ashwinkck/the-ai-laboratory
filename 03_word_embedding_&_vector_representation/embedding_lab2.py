
import requests
import numpy as np

URL = "http://localhost:11434/api/embed"

MODEL = "nomic-embed-text"

def get_embedding(text):

    payload = {
        "model": MODEL,
        "input": text
    }

    response = requests.post(
        URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    return np.array(result["embeddings"][0])


# Three sentences
sentence1 = "I love machine learning."

sentence2 = "I enjoy studying artificial intelligence."

sentence3 = "I like cooking Italian food."


# Generate embeddings
vector1 = get_embedding(sentence1)

vector2 = get_embedding(sentence2)

vector3 = get_embedding(sentence3)


# Calculate cosine similarity
def cosine_similarity(a, b):

    dot_product = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)

    magnitude_b = np.linalg.norm(b)

    similarity = dot_product / (
        magnitude_a * magnitude_b
    )

    return similarity


# Compare sentences
similarity_1_2 = cosine_similarity(
    vector1, vector2
)

similarity_1_3 = cosine_similarity(
    vector1, vector3
)


print("\n========== SEMANTIC SIMILARITY ==========")

print("\nSentence 1:")
print(sentence1)

print("\nSentence 2:")
print(sentence2)

print("\nSentence 3:")
print(sentence3)

print("\nSimilarity between sentence 1 and 2:")
print(round(float(similarity_1_2), 4))

print("\nSimilarity between sentence 1 and 3:")
print(round(float(similarity_1_3), 4))
