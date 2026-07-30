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

## FD-004

Title: Contracts Define the Platform

Status: Accepted

Decision

Every subsystem begins with a contract.

Implementations are replaceable.

The platform is defined by its interfaces, not its implementations.

Rationale

Stable contracts enable independent evolution of providers, workflows, memory backends, and tools while keeping the Runtime unchanged.

Consequences

- Interfaces are the source of truth.
- Implementations can be swapped freely.
- The Runtime remains independent of external frameworks and SDKs.

Title: Domain Models are Pure

Status: Accepted

Decision

Domain models must not depend on external frameworks.

They should contain only domain concepts and standard library types.

Rationale

Domain models represent the business language of the platform.

They should be portable, testable, and independent of infrastructure.

Consequences

- No FastAPI imports
- No Pydantic imports
- No database imports
- No provider-specific logic

## FD-005

Title: Domain Models are Pure

Status: Accepted

Decision

Domain models must not depend on external frameworks.

They should contain only domain concepts and standard library types.

Rationale

Domain models represent the business language of the platform.

They should be portable, testable, and independent of infrastructure.

Consequences

- No FastAPI imports
- No Pydantic imports
- No database imports
- No provider-specific logic

## FD-006

"Value Objects represent concepts, not primitives."

Meaning:

Don't do this:

task.id: UUID
task.created_at: datetime
task.metadata: dict

Do this:

task.id: TaskId
task.created_at: Timestamp
task.metadata: Metadata

When you read the code six months later, the type tells you what it means, not just how it's stored.

## FD-007 — AI Is a Capability, Not the Architecture

The architecture must remain independent of any specific AI implementation.

The Runtime orchestrates.

The Planner reasons.

The AI Engine provides intelligence.

The Provider executes model calls.

## FD-008 — One Diagram per Concern

Every diagram should answer one question only.

For example:

Diagram	Question it answers
Runtime Flow	How does a request travel through Vayu?
Planner Flow	How is a plan generated?
Memory Flow	How are memories retrieved and stored?
Tool Flow	How are capabilities resolved into concrete tools?
Workflow Flow	How does a workflow execute?
AI Engine Flow	How does Vayu interact with language models?
