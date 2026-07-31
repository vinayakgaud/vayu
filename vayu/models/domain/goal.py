"""
Goal domain model.

Represents a user's intent before it is translated into one or
more executable tasks.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from vayu.models.value_objects.ids import GoalId
from vayu.models.value_objects.metadata import Metadata
from vayu.models.value_objects.timestamp import Timestamp


@dataclass(slots=True, kw_only=True)
class Goal:
    """
    A user's desired outcome.

    Goals describe *what* the user wants, not *how* to achieve it.
    """

    description: str

    id: GoalId = field(default_factory=GoalId)

    constraints: list[str] = field(default_factory=list)

    success_criteria: list[str] = field(default_factory=list)

    metadata: Metadata = field(default_factory=Metadata)

    created_at: Timestamp = field(default_factory=Timestamp)
