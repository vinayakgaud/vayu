# Troubleshooting Guide

This document contains common development issues encountered while building Vayu and their solutions.

---

# Python

## Virtual Environment Not Activated

### Symptoms

```
ModuleNotFoundError
```

### Solution

Windows

```powershell
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

# UV

## Command Not Found

### Verify

```powershell
uv --version
```

### Reinstall

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

# FastAPI

## ModuleNotFoundError

Example

```
ModuleNotFoundError: No module named 'app'
```

### Cause

Running uvicorn from the wrong directory.

### Correct

Run from project root.

```powershell
uv run uvicorn api.app.main:app --reload
```

---

# CORS

## OPTIONS 405

### Cause

CORS middleware missing.

### Solution

Enable CORSMiddleware in FastAPI.

---

# Ollama

## 'ollama' is not recognized

### Cause

PATH not updated.

### Verify

```powershell
where.exe ollama
```

Restart terminal after installation.

---

## Empty Model List

```
ollama list
```

returns

```
NAME
```

### Cause

Model not downloaded successfully.

### Verify

```powershell
ollama pull qwen3:4b
```

---

## Model Not Found

```
404 model not found
```

### Cause

Manifest missing.

### Verify

```powershell
ollama list
```

---

## Connection Refused

### Cause

Ollama server not running.

### Solution

```powershell
ollama serve
```

---

## Wrong Model Directory

### Verify

```powershell
echo $env:OLLAMA_MODELS
```

Remove custom path

```powershell
[Environment]::SetEnvironmentVariable(
    "OLLAMA_MODELS",
    $null,
    "User"
)
```

Restart terminal.

---

# Gemini

## 404 Model Not Found

### Cause

Deprecated model.

### Solution

Use a supported model.

List models

```python
client.models.list()
```

---

## 429 Resource Exhausted

### Cause

Free quota exhausted.

### Solution

- Wait for quota reset
- Upgrade billing
- Use Ollama during development

---

# OpenAI

## 429 Insufficient Quota

### Cause

API credits unavailable.

### Solution

Check billing.

---

# Frontend

## Fetch Failed

### Cause

Backend not running.

### Verify

```
http://127.0.0.1:8000/docs
```

---

# Dependency Issues

Update

```powershell
uv sync
```

Upgrade

```powershell
uv lock --upgrade
uv sync
```

---

# Verify Development Environment

Python

```powershell
python --version
```

UV

```powershell
uv --version
```

Ollama

```powershell
ollama --version
```

Installed Models

```powershell
ollama list
```

Running Models

```powershell
ollama ps
```

Backend

```powershell
uv run uvicorn api.app.main:app --reload
```

Frontend

```powershell
npm run dev
```

---

# Last Resort

Delete

```
.venv
```

Recreate

```powershell
uv venv
uv sync
```

Reinstall frontend

```powershell
rm -r node_modules
rm package-lock.json
npm install
```
