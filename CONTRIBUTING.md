# Contributing to Vayu

Thank you for your interest in contributing to Vayu.

Our goal is to build a production-grade Agentic AI Runtime with clean architecture, strong engineering principles, and a focus on long-term maintainability.

---

# Development Setup

Follow the setup guides before contributing.

- docs/setup/uv.md
- docs/setup/ollama.md
- docs/setup/windows.md

---

# Repository Structure

```
api/                FastAPI Backend
frontend/           React Frontend
vayu/               Runtime Source Code
docs/               Documentation
tests/              Unit & Integration Tests
```

---

# Branch Strategy

Never commit directly to `main`.

Create a feature branch.

```
feature/runtime
feature/planner
feature/memory
feature/gmail-tool
```

Bug fixes

```
fix/runtime
fix/frontend
```

Documentation

```
docs/setup
docs/architecture
```

---

# Commit Convention

Use Conventional Commits.

Examples

```
feat(runtime): add execution runtime

feat(planner): introduce structured planning

fix(api): resolve CORS issue

docs(setup): add ollama guide

refactor(runtime): simplify orchestration

test(planner): add planner tests

chore(repo): update github templates
```

---

# Coding Standards

- Use Python 3.13+
- Use type hints everywhere.
- Avoid `Any` unless absolutely necessary.
- Keep functions small.
- Prefer composition over inheritance.
- Keep business logic outside API routes.
- Keep Runtime independent from AI providers.
- Keep AI providers independent from Runtime.

---

# Project Principles

Vayu follows:

- Clean Architecture
- SOLID Principles
- Domain Driven Design
- Dependency Injection
- Provider Abstraction
- Composition over Inheritance

---

# Pull Requests

Each PR should

- solve one problem
- be focused
- include documentation if required
- include tests where applicable

---

# Code Review Checklist

Before submitting

- Code formatted
- Type hints added
- Imports cleaned
- Tests passing
- Documentation updated
- No unnecessary dependencies

---

# Dependencies

Python

```
uv add package-name
```

Frontend

```
npm install package-name
```

Avoid adding dependencies unless necessary.

---

# Documentation

Update documentation whenever

- Architecture changes
- Setup changes
- Runtime changes
- Public APIs change

---

# Testing

Backend

```
pytest
```

Frontend

```
npm test
```

---

# Engineering Philosophy

We optimize for

- Readability
- Maintainability
- Extensibility
- Testability

over short-term convenience.

---

# Questions

If unsure about an architectural decision, create an ADR before implementing the change.
