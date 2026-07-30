# Core Domain

> **Version:** 0.1.0
> **Status:** Draft

---

# Purpose

Before building an Agent Runtime, we must define the domain that the runtime operates on.

This document establishes the core entities, responsibilities, and lifecycle of the platform.

Everything implemented in this repository should be expressible using these concepts.

---

# Core Philosophy

The platform is **Task-Centric**, not **Agent-Centric**.

Agents are workers.

Tasks are the work.

The Runtime exists to move Tasks from creation to completion.

```
User
    │
    ▼
Task
    │
    ▼
Plan
    │
    ▼
Execution
    │
    ▼
Result
```

Whether one agent or ten agents participate is an implementation detail.

---

# Core Domain Objects

## Goal

A Goal represents **what** the user ultimately wants to achieve.

Examples:

* Schedule a meeting
* Analyze a repository
* Research Agentic AI
* Generate a weekly report

A Goal never specifies *how* it should be accomplished.

---

## Task

A Task is the executable representation of a Goal.

Every user request becomes exactly one root Task.

Tasks may generate child Tasks during execution.

Example:

Goal

```
Prepare tomorrow's sprint meeting.
```

Generated Tasks

```
Read GitHub Issues

↓

Read Jira Tickets

↓

Summarize Progress

↓

Generate Agenda
```

---

## Plan

A Plan describes how a Task will be completed.

A Plan consists of ordered Steps.

Plans may change during execution.

Plans are created by the Planner.

Plans are executed by the Executor.

---

## Step

A Step represents one unit of work.

Examples:

* Search GitHub
* Read Calendar
* Query Database
* Send Email
* Generate Summary

Steps are atomic.

A Step should accomplish exactly one thing.

---

## Action

An Action is the actual execution of a Step.

Example

Step

```
Read Calendar
```

Action

```
Calendar Tool

↓

GET Events

↓

Return Result
```

---

## Observation

An Observation is any information produced while executing a Step.

Examples

* Tool output
* Search results
* Database rows
* LLM reasoning
* User approval
* Errors

Observations become part of execution context.

---

## Reflection

Reflection evaluates execution.

Questions include:

* Did the task succeed?
* Was the result useful?
* Should another step be added?
* Should the plan change?
* Should execution stop?

Reflection improves future decisions.

---

## Memory

Memory stores useful information beyond the current execution.

Future memory types include:

* Working Memory
* Conversation Memory
* Episodic Memory
* Semantic Memory
* Long-Term Memory

Memory is retrieved through interfaces rather than direct storage access.

---

## Result

Every Task produces exactly one Result.

Possible outcomes include:

* Success
* Partial Success
* Failed
* Cancelled

A Result contains:

* final answer
* execution summary
* observations
* execution metadata

---

# Runtime Concepts

The Runtime is responsible for orchestration.

It does not contain business logic.

Responsibilities:

* receive tasks
* initialize execution
* load memory
* invoke planner
* coordinate execution
* invoke reflection
* persist memory
* return results

---

# Planner

The Planner answers one question.

> How should this task be completed?

The Planner never executes anything.

Output

```
Task

↓

Execution Plan

↓

Steps
```

---

# Executor

The Executor answers another question.

> Can this step be completed?

The Executor performs work.

The Executor never decides the plan.

---

# Tool

A Tool represents an external capability.

Examples:

* Gmail
* Calendar
* GitHub
* Browser
* File System
* SQL Database
* Slack

Every Tool follows one contract.

The Runtime communicates only with the Tool Registry.

Never with concrete implementations.

---

# Tool Registry

Responsible for:

* discovering tools
* validating tools
* invoking tools
* returning observations

Adding a new Tool should never require changing Runtime logic.

---

# Provider

A Provider represents an external AI model.

Examples:

* OpenAI
* Anthropic
* Gemini
* Ollama

Business logic must never depend directly on a Provider.

---

# Workflow

A Workflow coordinates execution.

Responsibilities include:

* branching
* retries
* approvals
* checkpoints
* resumability
* state transitions

The Workflow Engine decides execution order.

It does not perform business logic.

---

# State

State represents the complete execution context of a Task.

It changes throughout execution.

State includes:

* Goal
* Task
* Plan
* Current Step
* Completed Steps
* Pending Steps
* Observations
* Memory
* Status
* Metadata

The Runtime owns State.

---

# Event

Every meaningful action generates an Event.

Examples:

* TaskCreated
* PlanGenerated
* StepStarted
* ToolInvoked
* ToolCompleted
* ReflectionCompleted
* TaskFinished

Events support logging, tracing and future observability.

---

# Relationships

```
Goal

↓

Task

↓

Plan

↓

Step

↓

Action

↓

Observation

↓

Reflection

↓

Memory

↓

Result
```

Every execution follows this lifecycle.

---

# Design Principles

* Goals express intent.
* Tasks represent work.
* Plans define strategy.
* Steps define execution units.
* Actions invoke capabilities.
* Observations capture knowledge.
* Reflection improves execution.
* Memory preserves context.
* Results conclude work.

Each concept owns exactly one responsibility.

---

# Future Evolution

The current model supports:

* Single-agent execution
* Multi-agent collaboration
* Long-running workflows
* Human approval
* Background execution
* Autonomous research
* Coding agents
* Business operations
* Distributed task execution

No new project should require changing these core concepts.

Instead, future capabilities should extend them.

---

# Guiding Principle

> **The Runtime orchestrates Tasks. Agents are replaceable. Tasks are not.**
