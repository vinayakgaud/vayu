from __future__ import annotations

# from vayu.core.planner.mock_planner import MockPlanner
from vayu.models.domain.goal import Goal
from vayu.core.planner.planner import Planner


class Runtime:

    def __init__(self):
        self.planner = Planner()

    def execute(self, goal: str):
      print("4. Runtime Started")

      plan = self.planner.plan(goal)

      print("5. Planner Finished")

      return plan
