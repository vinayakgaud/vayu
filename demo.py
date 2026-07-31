from vayu.core.runtime.runtime import Runtime
from vayu.models.domain.goal import Goal


runtime = Runtime()

goal = Goal(
    description="Summarize today's unread Gmail."
)

result = runtime.execute(goal)

print(result)
