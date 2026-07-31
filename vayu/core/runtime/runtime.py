from __future__ import annotations

# from vayu.core.planner.mock_planner import MockPlanner
from vayu.models.domain.goal import Goal
from vayu.core.planner.planner import Planner


class Runtime:

    def __init__(self):
        self.planner = Planner()

    def execute(self, goal: Goal) -> str:
        return self.planner.plan(goal)
