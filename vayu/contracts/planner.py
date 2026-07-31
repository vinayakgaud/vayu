from __future__ import annotations

from abc import ABC, abstractmethod

from vayu.models.domain.goal import Goal


class Planner(ABC):
    """Planner interface."""

    @abstractmethod
    def plan(self, goal: Goal) -> str:
        """Generate a plan from a goal."""
        raise NotImplementedError
