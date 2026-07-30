# Engineering Decisions

## Accepted

- Platform is task-centric.
- Runtime orchestrates tasks.
- Applications consume the platform.
- Every subsystem exposes contracts.
- Every external capability is represented as a Tool.
- AI providers are implementation details.
- Runtime depends on abstractions.
- Design before implementation.

# Founder Decisions

## FD-001

Title: Interface Before Implementation

Status: Accepted

Decision

Every subsystem must be designed in the following order:

Architecture
→ Contract
→ Implementation
→ Tests
→ Documentation

Rationale

Stable interfaces reduce coupling, improve testability, and allow implementations to evolve independently.

Consequences

- Every module starts with a contract.
- No implementation without an interface.
- Runtime depends on abstractions, never concrete implementations.

## FD-002

Title: Platform Before Application

Status: Accepted

Decision

Applications are consumers of the platform.

The platform must never depend on application code.

Rationale

This allows multiple intelligent applications to share the same runtime, tools, workflows and memory system without architectural coupling.

Consequences

- One platform
- Many applications
- Zero platform knowledge of applications

## FD-003

Title: Domain Before Technology

Status: Accepted

Decision

Folders represent business domains, not technologies.

Examples

Good

- workflow
- memory
- runtime
- planner

Bad

- helpers
- managers
- common
- misc
- services

Rationale

Business domains remain stable.

Technologies change.

Consequences

Developers navigate by concepts instead of implementation details.
