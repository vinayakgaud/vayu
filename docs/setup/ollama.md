# Ollama Setup Guide

## What is Ollama?

Ollama allows Vayu to run Large Language Models (LLMs) locally without relying on cloud providers.

Benefits:

- Free
- Offline
- Privacy Friendly
- Low Latency
- Provider Agnostic

---

# Installation

Download

https://ollama.com/download

Verify Installation

```powershell
ollama --version
```

Expected

```text
ollama version x.x.x
```

---

# Pull a Model

Recommended for development

```powershell
ollama pull qwen3:4b
```

Alternative Models

```powershell
ollama pull llama3.1:8b
```

```powershell
ollama pull gemma3:4b
```

---

# List Installed Models

```powershell
ollama list
```

---

# Show Running Models

```powershell
ollama ps
```

---

# Start Ollama Server

Normally starts automatically.

If needed

```powershell
ollama serve
```

---

# Run a Model

```powershell
ollama run qwen3:4b
```

Example

```
Explain Agentic AI
```

---

# Python SDK

Install

```powershell
uv add ollama
```

Example

```python
from ollama import Client

client = Client()

response = client.chat(
    model="qwen3:4b",
    messages=[
        {
            "role": "user",
            "content": "Hello"
        }
    ]
)

print(response["message"]["content"])
```

---

# Common Commands

Download Model

```powershell
ollama pull qwen3:4b
```

Delete Model

```powershell
ollama rm qwen3:4b
```

Update Model

```powershell
ollama pull qwen3:4b
```

List Models

```powershell
ollama list
```

Running Models

```powershell
ollama ps
```

Serve

```powershell
ollama serve
```

Stop Running Model

```powershell
ollama stop qwen3:4b
```

---

# Default Model Location

Windows

```
C:\Users\<username>\.ollama\models
```

---

# Environment Variable

By default, do NOT change

```
OLLAMA_MODELS
```

Only change it if storage relocation is required.

Current Value

```powershell
echo $env:OLLAMA_MODELS
```

Remove Override

```powershell
[Environment]::SetEnvironmentVariable("OLLAMA_MODELS", $null, "User")
```

---

# Verify Installation

```powershell
ollama --version
```

```powershell
ollama list
```

```powershell
ollama ps
```

---

# Troubleshooting

## 'ollama' is not recognized

Cause

- PATH not updated

Fix

Restart terminal.

Locate executable

```powershell
where.exe ollama
```

---

## model not found

Cause

Model was never downloaded successfully.

Verify

```powershell
ollama list
```

Download again

```powershell
ollama pull qwen3:4b
```

---

## Empty ollama list

Possible Causes

- Download interrupted
- Wrong OLLAMA_MODELS location
- Manifest missing

Verify

```powershell
echo $env:OLLAMA_MODELS
```

---

## Connection Refused

Start the server

```powershell
ollama serve
```

---

## Test Connection

Create

```python
from ollama import Client

client = Client()

response = client.chat(
    model="qwen3:4b",
    messages=[
        {
            "role":"user",
            "content":"Say Hello"
        }
    ]
)

print(response["message"]["content"])
```

Run

```powershell
python test_ollama.py
```

---

# Best Practices

- Use local models for development.
- Keep cloud providers optional.
- Never hardcode model names.
- Read model names from configuration.
- Use provider abstraction.
- Keep Runtime independent from the LLM provider.
