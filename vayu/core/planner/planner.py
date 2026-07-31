from vayu.ai.providers.ollama_provider import OllamaProvider


class Planner:

    def __init__(self):
        self.provider = OllamaProvider()

    def plan(self, goal: str) -> str:
        return self.provider.generate_plan(goal)
