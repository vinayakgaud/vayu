"""
Workflow step enumerations.
"""

from __future__ import annotations
from enum import StrEnum

class StepStatus(StrEnum):
    """Execution state of an individual workflow step."""

    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"
