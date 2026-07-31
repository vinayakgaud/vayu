from vayu.contracts.planner import Planner
from vayu.models.domain.goal import Goal


class MockPlanner(Planner):

    def plan(self, goal: Goal) -> str:
        return f"Plan generated for: {goal.description}"
