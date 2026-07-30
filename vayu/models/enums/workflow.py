"""
Workflow enumerations.
"""

from __future__ import annotations

from enum import StrEnum


class WorkflowStatus(StrEnum):
    """Represents the lifecycle of a workflow."""

    CREATED = "created"
    RUNNING = "running"
    PAUSED = "paused"
    FAILED = "failed"
    COMPLETED = "completed"


class WorkflowNodeType(StrEnum):
    """Supported workflow node types."""

    TASK = "task"
    CONDITION = "condition"
    PARALLEL = "parallel"
    HUMAN_APPROVAL = "human_approval"
    END = "end"
