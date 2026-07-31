from __future__ import annotations
from urllib import response

from ollama import Client

SYSTEM_PROMPT = """
You are an execution planner.

Return ONLY valid JSON.

Schema:

{
  "goal": "",
  "summary": "",
  "steps": [
    {
      "id": 1,
      "title": "",
      "tool": "",
      "action": "",
      "reasoning": ""
    }
  ]
}

Never use markdown.
Never explain.
Never answer the user's question.
"""

class OllamaProvider:
    MODEL = "qwen3:4b"

    def __init__(self) -> None:
        self.client = Client(host="http://localhost:11434")

    def generate_plan(self, goal: str) -> str:
        print("8. Sending request to Ollama")
        response = self.client.chat(
            model=self.MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": f"""
                      Return ONLY JSON.

                      No reasoning.
                      No thinking.
                      No explanation.

                      Goal:

                      {goal}
                      """,
                },
            ],
            options={
                "temperature": 0,
                "num_predict": 800,
            },
        )
        print("9. Ollama Responded")
        print(type(response))
        print(response)
        print("Thinking:")
        print(response.message.thinking)
        print("Content:")
        print(response.message.content)
        return response.message.content
