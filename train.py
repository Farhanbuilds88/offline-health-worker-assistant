import torch
from datasets import load_dataset
from transformers import (
    AutoTokenizer,
    AutoModelForCausalLM,
    Trainer,
    TrainingArguments,
    DataCollatorForLanguageModeling,
)
from peft import LoraConfig


MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"
DATASET_FILE = "training_data.jsonl"


print("Loading dataset...")

dataset = load_dataset(
    "json",
    data_files=DATASET_FILE,
    split="train"
)

print("Number of training examples:", len(dataset))


print("Loading tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token


print("Loading model...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float32
)

print("Model loaded.")


def format_example(example):
    text = (
        "### Instruction:\n"
        + example["instruction"]
        + "\n\n"
        "### Response:\n"
        + example["response"]
    )

    return {"text": text}


dataset = dataset.map(format_example)


def tokenize(example):
    return tokenizer(
        example["text"],
        truncation=True,
        max_length=256,
    )


tokenized_dataset = dataset.map(
    tokenize,
    batched=True,
    remove_columns=dataset.column_names
)


print("Applying LoRA...")

lora_config = LoraConfig(
    r=8,
    lora_alpha=16,
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM",
    target_modules=["q_proj", "v_proj"],
)

model.add_adapter(lora_config)


training_args = TrainingArguments(
    output_dir="./qwen-health-lora",
    num_train_epochs=2,
    per_device_train_batch_size=1,
    gradient_accumulation_steps=1,
    learning_rate=2e-4,
    logging_steps=1,
    save_strategy="epoch",
    report_to="none",
    fp16=False,
    bf16=False,
)


trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    data_collator=DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    ),
)


print("Starting LoRA fine-tuning...")

trainer.train()

print("Training finished.")

trainer.save_model("./qwen-health-lora")
tokenizer.save_pretrained("./qwen-health-lora")

print("LoRA adapter saved to ./qwen-health-lora")