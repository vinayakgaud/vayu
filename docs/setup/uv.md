# UV Setup Guide

## What is UV?

UV is a fast Python package manager and virtual environment manager written in Rust.

Vayu uses UV instead of pip because it is:
- Extremely fast
- Dependency lockfile support
- Reproducible environments
- Modern Python workflow

---

## Install UV

### Windows

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify

```powershell
uv --version
```

---

## Create Virtual Environment

```powershell
uv venv
```

---

## Activate Virtual Environment

### Windows

```powershell
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

---

## Install Dependencies

```powershell
uv sync
```

---

## Add Dependency

```powershell
uv add fastapi
```

Example

```powershell
uv add ollama
uv add google-genai
```

---

## Remove Dependency

```powershell
uv remove google-genai
```

---

## Update Lockfile

```powershell
uv lock
```

---

## Sync Environment

```powershell
uv sync
```

---

## List Installed Packages

```powershell
uv pip list
```

---

## Upgrade Packages

```powershell
uv lock --upgrade
uv sync
```

---

## Common Commands

Create Environment

```powershell
uv venv
```

Activate

```powershell
.venv\Scripts\activate
```

Install

```powershell
uv sync
```

Add Package

```powershell
uv add package-name
```

Run Python

```powershell
uv run python main.py
```

Run Uvicorn

```powershell
uv run uvicorn api.app.main:app --reload
```

---

## Best Practices

- Never use pip directly.
- Always use `uv add`.
- Commit `uv.lock`.
- Do not commit `.venv`.
