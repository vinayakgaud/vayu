"""
Strongly typed identifiers used throughout the Vayu domain.

Each identifier wraps a UUID to provide semantic meaning and
prevent accidental misuse between different domain entities.
"""

from __future__ import annotations
from uuid import UUID, uuid4
from dataclasses import dataclass, field

#frozen for immutable, slots for memory efficiency and faster attribute access
#default_factory=uuid4 to automatically generate a new UUID when an instance is created

@dataclass(frozen=True, slots=True)
class TaskId:
  """Unique identifier for a Task"""
  value: UUID = field(default_factory=uuid4)

@dataclass(frozen=True, slots=True)
class WorkflowId:
  """Unique identifier for a Workflow"""
  value: UUID = field(default_factory=uuid4)

@dataclass(frozen=True, slots=True)
class StepId:
    """Unique identifier for a Workflow Step."""

    value: UUID = field(default_factory=uuid4)

@dataclass(frozen=True, slots=True)
class ObservationId:
    """Unique identifier for an Observation."""
    value: UUID = field(default_factory=uuid4)

@dataclass(frozen=True, slots=True)
class GoalId:
    """Unique identifier for a Goal."""
    value: UUID = field(default_factory=uuid4)
