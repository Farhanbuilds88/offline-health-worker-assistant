import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

BASE_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"
ADAPTER = "./qwen-health-lora"
OUTPUT = "./qwen-health-merged"

print("Loading base model...")

tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL)

base_model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    dtype=torch.float32
)

print("Loading LoRA adapter...")

model = PeftModel.from_pretrained(
    base_model,
    ADAPTER
)

print("Merging LoRA adapter into base model...")

model = model.merge_and_unload()

print("Saving merged model...")

model.save_pretrained(
    OUTPUT,
    safe_serialization=True
)

tokenizer.save_pretrained(OUTPUT)

print("Merged model saved to:", OUTPUT)