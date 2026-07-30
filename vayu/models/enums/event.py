"""
Platform event enumerations.
"""

from __future__ import annotations

from enum import StrEnum


class EventType(StrEnum):
    """Events emitted by the runtime."""

    TASK_CREATED = "task_created"
    TASK_STARTED = "task_started"
    TASK_COMPLETED = "task_completed"
    TASK_FAILED = "task_failed"

    PLAN_CREATED = "plan_created"

    STEP_STARTED = "step_started"
    STEP_COMPLETED = "step_completed"
    STEP_FAILED = "step_failed"

    TOOL_STARTED = "tool_started"
    TOOL_COMPLETED = "tool_completed"

    MEMORY_UPDATED = "memory_updated"

    REFLECTION_COMPLETED = "reflection_completed"
