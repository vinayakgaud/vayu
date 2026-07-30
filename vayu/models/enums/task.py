"""
Task-related enumerations.

These enums define the lifecycle and priority of tasks within Vayu.
"""

from __future__ import annotations
from enum import StrEnum

class TaskStatus(StrEnum):
  """Represents the lifecycle state of a task."""

  PENDING = "pending"
  ANALYZING = "analyzing"
  PLANNING = "planning"
  READY = "ready"
  RUNNING = "running"
  WAITING = "waiting"
  PAUSED = "paused"
  FAILED = "failed"
  COMPLETED = "completed"
  CANCELLED = "cancelled"

class Priority(StrEnum):
  """Represents task execution priority."""

  LOW = "low"
  MEDIUM = "medium"
  HIGH = "high"
  CRITICAL = "critical"
