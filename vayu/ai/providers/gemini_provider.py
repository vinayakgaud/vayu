from __future__ import annotations

import os

from dotenv import load_dotenv
from google import genai

load_dotenv()


class GeminiProvider:
    def __init__(self) -> None:
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY is not configured.")

        self.client = genai.Client(api_key=api_key)

    def generate_plan(self, goal: str) -> str:
        try:
            response = self.client.models.generate_content(
                model="gemini-2.5-pro",
                contents=f"""
You are an expert AI planner.

Convert the following goal into a detailed execution plan.

Goal:
{goal}
""",
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text

        except Exception as exc:
            raise RuntimeError(
                f"Gemini planning failed: {exc}"
            ) from exc
