import type {
  ExecuteRequest,
  ExecuteResponse,
} from "../types/runtime";

const BASE_URL = "http://127.0.0.1:8000";

export async function executeGoal(
  payload: ExecuteRequest,
): Promise<ExecuteResponse> {
  const response = await fetch(`${BASE_URL}/execute`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error("Execution failed.");
  }

  return response.json();
}
