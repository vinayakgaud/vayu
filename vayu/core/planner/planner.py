from vayu.ai.providers.ollama_provider import OllamaProvider


class Planner:

    def __init__(self):
        self.provider = OllamaProvider()

    def plan(self, goal: str):
        print("6. Calling Provider")

        response = self.provider.generate_plan(goal)

        print("7. Provider Returned")

        return response
