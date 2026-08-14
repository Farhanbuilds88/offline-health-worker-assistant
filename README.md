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
