from transformers import AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-3B-Instruct"

print("Loading Qwen tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

text = "Artificial intelligence is something else!"

#Converting texts into token IDs
token_ids = tokenizer.encode(
    text,
    add_special_tokens=False
)

#converting token ids into rwadable token pieces
tokens = tokenizer.convert_ids_to_tokens(token_ids)

print("\n Original text:")
print(text)

print("\n Token pieces:")
print(tokens)


print("\nToken IDs:")
print(token_ids)

print("\nTotal tokens:")
print(len(token_ids))

# Reconstruct the original text
decoded_text = tokenizer.decode(token_ids)

print("\nDecoded text:")
print(decoded_text)


# --------------------------------
# EXPERIMENT 2: Multiple Sentences
# --------------------------------

test_sentences = [
    "Hello",
    "Hello world",
    "Hello, world!",
    "Artificial Intelligence",
    "artificialintelligence",
    "AI is changing software engineering.",
    "def calculate_sum(a, b): return a + b"
]

print("\n========== TOKENIZATION EXPERIMENT ==========")

for sentence in test_sentences:

    # Convert sentence into token IDs
    ids = tokenizer.encode(
        sentence,
        add_special_tokens=False
    )

    # Convert IDs into readable token pieces
    tokens = tokenizer.convert_ids_to_tokens(ids)

    print("\nOriginal text:", sentence)
    print("Tokens:", tokens)
    print("Token IDs:", ids)
    print("Token count:", len(ids))
