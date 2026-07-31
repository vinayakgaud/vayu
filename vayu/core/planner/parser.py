"""
Planner output parser.
"""

from __future__ import annotations

import json

from vayu.models.domain.execution_plan import (
    ExecutionPlan,
    PlanStep,
)


class PlannerParser:

    @staticmethod
    def parse(response: str) -> ExecutionPlan:

        data = json.loads(response)

        steps = [
            PlanStep(**step)
            for step in data["steps"]
        ]

        return ExecutionPlan(
            goal=data["goal"],
            summary=data["summary"],
            steps=steps,
        )
