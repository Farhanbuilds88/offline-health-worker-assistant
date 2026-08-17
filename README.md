# Offline Health Worker Assistant

An offline AI-based health assistant designed to support health workers in Gilgit-Baltistan during emergency situations.

## Initial Development — 14 August 2026

### Lightweight LLM Research

Several lightweight Large Language Models were investigated for use in an offline healthcare assistant.

The main requirements were:

- Local execution
- Offline inference
- Low resource requirements
- Fast response generation
- Suitability for deployment on limited hardware

### Base Model Selection

After testing lightweight models, **Qwen2.5-0.5B-Instruct** from Hugging Face was selected as the initial base model for further development.

The model was selected because of its relatively small size and ability to run locally using Ollama.

### Initial Setup

The local environment was prepared for:

- Running the Qwen2.5-0.5B model
- Testing offline inference
- Preparing the model for healthcare-specific customization

Further development will focus on adapting the selected model to the requirements of the offline health-worker assistant.

## Model Fine-Tuning — 15 August 2026

### Mock Healthcare Dataset

A small mock healthcare dataset was created to simulate project-specific healthcare information for regions of Gilgit-Baltistan.

The dataset contains information such as:

- Region
- Common conditions
- Typical symptoms
- Available healthcare resources

### LoRA Fine-Tuning

The selected Qwen2.5-0.5B-Instruct model was fine-tuned using **LoRA (Low-Rank Adaptation)** to evaluate whether the lightweight model could be adapted to the requirements of the offline health-worker assistant.

The training data was prepared in JSONL format and used to train the model with a lightweight parameter-efficient fine-tuning approach.

### Model Evaluation

The fine-tuned model was tested and its responses were compared with the original base Qwen2.5-0.5B model to evaluate the effect of the fine-tuning process.

## Model Merging and GGUF Conversion — 16–17 August 2026

### LoRA Model Merging

The trained LoRA adapter was merged with the original Qwen2.5-0.5B-Instruct base model to create a standalone fine-tuned model.

### GGUF Conversion

The merged model was converted from the Hugging Face format to **GGUF** using `llama.cpp`.

An F16 GGUF model was generated as an intermediate format before quantization.

### Model Preparation

The resulting F16 GGUF model was prepared for further compression through quantization and integration with Ollama for fully offline inference.
