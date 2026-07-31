from __future__ import annotations

from ollama import Client


class OllamaProvider:
    MODEL = "qwen3:8b"

    def __init__(self) -> None:
        self.client = Client(host="http://localhost:11434")

    def generate_plan(self, goal: str) -> str:
        response = self.client.chat(
            model=self.MODEL,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Vayu's planning engine."
                        " Break the user's goal into executable steps."
                    ),
                },
                {
                    "role": "user",
                    "content": goal,
                },
            ],
        )

        return response["message"]["content"]
