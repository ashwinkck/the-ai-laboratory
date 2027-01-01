from transformers import AutoTokenizer

MODEL_NAME = "Qwen/Qwen2.5-3B-Instruct"

print("Loading Qwen tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

text = "Artificial intelligence is something else!"
