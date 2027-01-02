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